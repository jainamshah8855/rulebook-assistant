# One-page note

## Tools used
Python, Ollama, qwen2.5:1.5b, nomic-embed-text, Streamlit, pypdf, a small BM25 search, Excel.

Claude (AI assistant) helped write the code, draft the 25 questions, mark the answers, score the universities and draft these documents. I installed and ran everything on my laptop and collected the test results.

## Time spent
[FILL IN] hours.

## What I learned
Showing the source page is not enough: the model read the right page and still gave a wrong attendance answer. Adding meaning-based search did not improve accuracy.

## Week one with you
- Day 1: ask your team which documents and questions matter most.
- Day 2: move number checks and formulas out of the model into code.
- Day 3: make it refuse unless a sentence in the document supports the answer.
- Day 4: build a larger test set from real user questions, and compare one other model under 4 billion parameters.
- Day 5: package a one-click install and try it with a few users.
