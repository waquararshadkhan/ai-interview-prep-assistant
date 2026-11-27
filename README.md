# DSA & SQL Interview-Prep Assistant (RAG)

A small Streamlit app that answers DSA and SQL interview questions **only from a set of study notes**, shows which note sections it used, and says *"My notes don't cover this yet."* instead of guessing.

**Live demo:** _add your Streamlit link here_

## How it works

```
question ──► TF-IDF search over notes/ (top 3 sections) ──► Gemini answers from those sections only ──► answer + sources
                     │
                     └─ nothing relevant found ──► "My notes don't cover this yet." (no AI call)
```

1. `notes/` holds 12 Markdown files (arrays, sliding window, hashing, binary search, linked lists, trees/graphs, DP, sorting, and four SQL topics). Each `## ` heading becomes one searchable section (45 in total).
2. `rag.py` indexes the sections with TF-IDF (scikit-learn) and retrieves the 3 most similar to the question.
3. Only those sections are sent to Google Gemini (`gemini-flash-latest`, free tier, temperature 0.2) with instructions to answer from them, cite section ids, and refuse to use outside knowledge.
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
| Right note section in top 3 (29 in-scope questions) | **29/29 (100%)** |
| Answers containing the expected key ideas (keyword check) | _run with --answers_ |
| Average latency per question | _run with --answers_ |

Results are saved to `eval/results.csv` with an empty `answer_ok_manual` column for checking answers by hand.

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
