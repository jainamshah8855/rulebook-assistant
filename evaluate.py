import csv, sys, psutil
import rag

method = sys.argv[1] if len(sys.argv) > 1 else "bm25"
if method == "hybrid":
    rag.vectors()  # index first so it does not count as response time
rag.answer("warm up", method)
rows, peak = [], 0
for r in csv.DictReader(open("questions.csv", encoding="utf-8")):
    text, hits, secs = rag.answer(r["question"], method)
    models = rag.requests.get(rag.OLLAMA + "/ps").json()["models"]
    mem = sum(m["size"] for m in models) + psutil.Process().memory_info().rss
    peak = max(peak, mem)
    rows.append({**r, "answer": text, "pages_used": " ".join(str(p) for p, _ in hits),
                 "seconds": round(secs, 2), "correct_0_or_1": "", "made_up_0_or_1": ""})
    print(r["id"], f"{secs:.1f}s")
with open(f"results_{method}.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
print(f"Average time: {sum(r['seconds'] for r in rows)/len(rows):.2f}s")
print(f"Peak memory (models + script): {peak/1e9:.2f} GB")
