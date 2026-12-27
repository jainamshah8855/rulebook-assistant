# Ask the rulebook: offline question answering over PDEU B.Tech rules

Runs on your laptop with qwen2.5:1.5b. Shows the pages and passages used for each answer.

## Run it (Windows)
1. Install Python 3.10+ (tick "Add python.exe to PATH") and Ollama (ollama.com).
2. Click Code, Download ZIP, extract it, and open a terminal in that folder. Run:

```
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text
python -m pip install -r requirements.txt
```

3. Create a folder named `data`. Save https://api.pdeu.ac.in/pdpu/resources/btech-academic-rules-2024.pdf inside it as `rules.pdf`.
4. Run `python -m streamlit run app.py`, then open http://localhost:8501

Downloads are about 1.3 GB plus Python packages, so time depends on your connection. Internet is needed only for setup.

## Test it
Run `python evaluate.py bm25` and `python evaluate.py hybrid`, mark the result files, then run `python score.py results_bm25.csv`. This overwrites the included results, so copy them first.

## Results (25 questions)

| Measure | bm25 | hybrid |
|---|---|---|
| Accuracy | 19/25 (76%) | 19/25 (76%) |
| Made-up answers | 3/25 (12%) | 6/25 (24%) |
| Average response time | 2.46 s | 4.79 s |
| Peak memory | 1.21 GB | 1.54 GB |

We use bm25. Do not rely on it for eligibility decisions.

## Three worst failures and next fixes
1. It told a student with 75% attendance they could sit the exam (minimum 80%). Fix: compare numbers in code.
2. It invented a re-examination fee. Fix: require a supporting sentence, otherwise refuse.
3. Hybrid turned CPI 7.5 into 6.36% instead of 70%. Fix: calculate formulas in code.
