# Ask the rulebook: offline question answering

1. Install Python 3.10+ and Ollama (ollama.com).
2. `ollama pull qwen2.5:1.5b` and `ollama pull nomic-embed-text`
3. `pip install -r requirements.txt`
4. Save the rulebook as `data/rules.pdf` (suggested: PDEU B.Tech academic rules,
   https://api.pdeu.ac.in/pdpu/resources/btech-academic-rules-2024.pdf)
5. `streamlit run app.py`

Test: `python evaluate.py bm25`, then `python evaluate.py hybrid`.
Mark each answer 0 or 1 in the results files, then `python score.py results_bm25.csv`.

Internet is needed only for setup. Page numbers shown are PDF page positions.
