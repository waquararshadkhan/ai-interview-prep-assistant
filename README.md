# DSA & SQL Interview-Prep Assistant (RAG)

A small Streamlit app that answers DSA and SQL interview questions **only from a set of study notes**, shows which note sections it used, and says *"My notes don't cover this yet."* instead of guessing.

**Live demo:** https://ai-interview-prep-assistant-apj5mpavpcmckobnwjwphs.streamlit.app/

## How it works

```
question ──► TF-IDF search over notes/ (top 3 sections) ──► Gemini answers from those sections only ──► answer + sources
                     │
                     └─ nothing relevant found ──► "My notes don't cover this yet." (no AI call)
```

1. `notes/` holds 12 Markdown files (arrays, sliding window, hashing, binary search, linked lists, trees/graphs, DP, sorting, and four SQL topics). Each `## ` heading becomes one searchable section (45 in total).
2. `rag.py` indexes the sections with TF-IDF (scikit-learn, word 1-2 grams with light stemming) and retrieves the 3 most similar to the question.
3. Only those sections are sent to Google Gemini (free tier, temperature 0.2) with instructions to answer from them, cite section ids, and refuse to use outside knowledge. If a model is busy or out of free quota, the next Flash model is tried (3.8 → 3.7 → 3.5 → 3.1-lite).
4. `app.py` is the Streamlit chat UI.

**Why TF-IDF instead of embeddings?** With 45 short sections, keyword search already finds the right section for every in-scope test question. It also needs no extra model download, so the app stays light enough for the free Streamlit tier.

## Evaluation

`eval/questions.json` has 30 test questions: 29 that the notes cover and 1 that they don't (to check the assistant refuses instead of guessing).

```bash
python eval/run_eval.py            # retrieval only (free)
python eval/run_eval.py --answers  # also scores answers (needs GEMINI_API_KEY)
```

| Metric | Result |
|---|---|
| Right note section ranked **first** (29 in-scope questions) | **29/29 (100%)** |
| Off-topic question answered with "My notes don't cover this yet." | **Yes** (no AI call needed) |
| Answers correct on manual review | **29/30** (the 30th hit a Google 503 "high demand" error on every model) |
| Answers passing the automatic keyword check | 26/30 (3 misses were correct answers worded differently, e.g. "two-pointers") |
| Average latency per question | 14.6 s (includes waiting on busy/over-quota free models before falling back) |

Full answers and verdicts are in `eval/results.csv`.

### What I changed after testing

- **Search:** plain word matching treated "work" and "works" as different words, so "How does binary search work?" missed the main section. Adding light suffix stripping fixed that (right section ranked first for 29/29), while off-topic questions still score 0.
- **Free-tier limits:** the free tier allows about 20 requests per day per model and the newest model is often overloaded. The app now falls back through four Flash models on 503/429/404 errors instead of failing.

## Run locally

```bash
pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"        # PowerShell; free key at https://aistudio.google.com/apikey
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this folder to a public GitHub repo.
2. On share.streamlit.io, create a new app from the repo, with `app.py` as the main file.
3. In **App settings → Secrets**, add `GEMINI_API_KEY = "your-key"`.

## Next improvements

- Swap TF-IDF for embeddings if the notes grow large enough that keyword search starts missing.
- Add a mock-interview mode that asks a question and grades the user's answer.
- Log real user questions to find topics the notes are missing.
