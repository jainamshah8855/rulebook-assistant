import os, re, math, time, functools, requests
from collections import Counter
from pypdf import PdfReader

OLLAMA = "http://localhost:11434/api"
MODEL = os.getenv("MODEL", "qwen2.5:1.5b")
EMBED = "nomic-embed-text"
PDF = os.getenv("PDF", "data/rules.pdf")
REFUSAL = "Not in the rulebook. Please ask the examination office."

def words(t):
    return re.findall(r"[a-z0-9]+", t.lower())

def post(path, body):
    r = requests.post(f"{OLLAMA}/{path}", json=body, timeout=600)
    r.raise_for_status()
    return r.json()

def embed(texts):
    return post("embed", {"model": EMBED, "input": texts})["embeddings"]

@functools.lru_cache
def chunks(size=180, overlap=40):
    out = []
    for page, p in enumerate(PdfReader(PDF).pages, 1):
        w = (p.extract_text() or "").split()
        for i in range(0, len(w), size - overlap):
            out.append((page, " ".join(w[i:i + size])))
    if not out:
        raise SystemExit("No text found. The PDF may be a scan; pick a text PDF.")
    return tuple(out)

@functools.lru_cache
def vectors():
    c = chunks()
    out = []
    for i in range(0, len(c), 32):
        out += embed(["search_document: " + t for _, t in c[i:i + 32]])
    return out

def bm25(q):
    docs = [Counter(words(t)) for _, t in chunks()]
    n = len(docs)
    avg = sum(sum(d.values()) for d in docs) / n
    scores = [0.0] * n
    for term in set(words(q)):
        df = sum(term in d for d in docs)
        idf = math.log(1 + (n - df + 0.5) / (df + 0.5))
        for i, d in enumerate(docs):
            f = d[term]
            scores[i] += idf * f * 2.5 / (f + 1.5 * (0.25 + 0.75 * sum(d.values()) / avg))
    return sorted(range(n), key=lambda i: -scores[i])

def semantic(q):
    v = embed(["search_query: " + q])[0]
    s = [sum(a * b for a, b in zip(v, d)) for d in vectors()]
    return sorted(range(len(s)), key=lambda i: -s[i])

def retrieve(q, method, k=4):
    ranks = [bm25(q)] + ([semantic(q)] if method == "hybrid" else [])
    score = Counter()
    for r in ranks:
        for pos, i in enumerate(r):
            score[i] += 1 / (60 + pos)
    return [chunks()[i] for i, _ in score.most_common(k)]

def answer(q, method="bm25"):
    start = time.time()
    hits = retrieve(q, method)
    context = "\n\n".join(f"[Page {p}] {t}" for p, t in hits)
    system = ("Answer only from the rulebook passages. Be brief and cite pages like [Page 3]. "
              f"If the passages do not contain the answer, reply exactly: {REFUSAL}")
    res = post("chat", {"model": MODEL, "stream": False,
        "options": {"temperature": 0, "num_ctx": 4096},
        "messages": [{"role": "system", "content": system},
                     {"role": "user", "content": f"{context}\n\nQuestion: {q}"}]})
    return res["message"]["content"].strip(), hits, time.time() - start
