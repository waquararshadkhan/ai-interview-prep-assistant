"""Evaluate the assistant on 30 test questions.

Part 1 - retrieval (free, no API key): is the right note section in the top 3 results?
Part 2 - answers (needs GEMINI_API_KEY, free tier): does the answer contain
the expected key ideas, and does the out-of-scope question get "My notes don't cover this yet."?
Results are written to eval/results.csv; check the answers by hand too, keyword
matching is only a first pass.

Usage:
    python eval/run_eval.py              # retrieval only
    python eval/run_eval.py --answers    # retrieval + answers
"""

import csv
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from collections import Counter  # noqa: E402

from rag import NOT_COVERED, Retriever, answer, load_chunks, make_client  # noqa: E402

PAUSE_SECONDS = 5  # stay under the free tier's requests-per-minute limit


def main() -> None:
    with_answers = "--answers" in sys.argv
    questions = json.loads((ROOT / "eval" / "questions.json").read_text(encoding="utf-8"))
    retriever = Retriever(load_chunks())

    if with_answers and not os.environ.get("GEMINI_API_KEY"):
        sys.exit("Set GEMINI_API_KEY to run the answer evaluation.")
    client = make_client() if with_answers else None

    rows, retrieval_hits, answer_hits, in_scope = [], 0, 0, 0
    models_used = Counter()
    total_in, total_out, total_time = 0, 0, 0.0

    for item in questions:
        hits = retriever.search(item["q"])
        topics = [c.id.split("#")[0] for c, _ in hits]
        if item["topic"] is None:
            retrieved_ok = True  # nothing to retrieve; graded on the answer instead
        else:
            in_scope += 1
            retrieved_ok = item["topic"] in topics
            retrieval_hits += retrieved_ok

        row = {"question": item["q"], "expected_topic": item["topic"], "retrieved": ", ".join(c.id for c, _ in hits),
               "retrieval_ok": retrieved_ok}

        if with_answers:
            start = time.time()
            try:
                result = answer(client, retriever, item["q"])
            except Exception as e:  # record the failure and keep going
                result = {"answer": f"ERROR: {str(e)[:120]}", "usage": None, "model": None}
            total_time += time.time() - start
            if result["usage"]:  # an AI call was made - pause for the rate limit
                models_used[result.get("model")] += 1
                time.sleep(PAUSE_SECONDS)
            text = result["answer"]
            if result["usage"]:
                total_in += result["usage"]["input_tokens"]
                total_out += result["usage"]["output_tokens"]
            if item["topic"] is None:
                ok = text.strip() == NOT_COVERED
            else:
                ok = all(k.lower() in text.lower() for k in item["keywords"])
            answer_hits += ok
            row.update({"answer": text, "answer_ok_auto": ok, "answer_ok_manual": ""})
        rows.append(row)

    out = ROOT / "eval" / "results.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Retrieval: right note in top 3 for {retrieval_hits}/{in_scope} in-scope questions "
          f"({retrieval_hits / in_scope:.0%})")
    if with_answers:
        n = len(questions)
        print(f"Answers (keyword check): {answer_hits}/{n} ({answer_hits / n:.0%})")
        print(f"Models used: {dict(models_used)}")
        print(f"Avg latency: {total_time / n:.1f}s | "
              f"avg tokens per question in/out: {total_in // n}/{total_out // n} (free tier)")
    print(f"Details written to {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
