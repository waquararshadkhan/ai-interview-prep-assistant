"""Retrieval-augmented answering over a folder of Markdown notes.

Pipeline:
1. Load every .md file in notes/ and split it into chunks at "## " headings.
2. Index the chunks with TF-IDF (scikit-learn) - small, fast, no GPU needed.
3. For a question, retrieve the top-k most similar chunks.
4. Send only those chunks to Gemini and ask it to answer from them,
   citing the chunk ids it used, or say the notes don't cover it.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

from google import genai
from google.genai import types
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

NOTES_DIR = Path(__file__).parent / "notes"
# "gemini-flash-latest" always points to Google's current Flash model (free tier).
# Override with the GEMINI_MODEL environment variable if Google renames it.
MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
TOP_K = 3
MIN_SCORE = 0.05  # below this, retrieval found nothing relevant
NOT_COVERED = "My notes don't cover this yet."

SYSTEM_PROMPT = f"""You are an interview-prep tutor for DSA and SQL.
Answer ONLY from the notes provided in the user message. Each note chunk has an id like [arrays#2].
Rules:
- Keep answers short: 3-8 sentences or a short list, plus a tiny code/SQL example when it helps.
- End with a line "Sources: [id], [id]" listing the chunk ids you actually used.
- If the notes do not contain the answer, reply exactly: "{NOT_COVERED}" and nothing else.
Do not use outside knowledge to fill gaps."""


@dataclass
class Chunk:
    id: str
    title: str
    text: str


def load_chunks(notes_dir: Path = NOTES_DIR) -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in sorted(notes_dir.glob("*.md")):
        topic = path.stem
        parts = re.split(r"\n(?=## )", path.read_text(encoding="utf-8"))
        n = 0
        for part in parts:
            part = part.strip()
            if not part.startswith("## "):
                continue  # skip the file's H1 intro
            n += 1
            title = part.splitlines()[0].lstrip("# ").strip()
            chunks.append(Chunk(id=f"{topic}#{n}", title=title, text=part))
    return chunks


class Retriever:
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform(c.title + " " + c.text for c in chunks)

    def search(self, query: str, k: int = TOP_K) -> list[tuple[Chunk, float]]:
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix)[0]
        ranked = scores.argsort()[::-1][:k]
        return [(self.chunks[i], float(scores[i])) for i in ranked if scores[i] >= MIN_SCORE]


def make_client(api_key: str | None = None) -> genai.Client:
    # Falls back to the GEMINI_API_KEY environment variable when api_key is None.
    return genai.Client(api_key=api_key or os.environ.get("GEMINI_API_KEY"))


def answer(client: genai.Client, retriever: Retriever, question: str) -> dict:
    hits = retriever.search(question)
    if not hits:
        return {"answer": NOT_COVERED, "sources": [], "usage": None}

    context = "\n\n".join(f"[{c.id}] {c.text}" for c, _ in hits)
    response = client.models.generate_content(
        model=MODEL,
        contents=f"Notes:\n{context}\n\nQuestion: {question}",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.2,  # factual answers from notes - keep it steady
            max_output_tokens=2048,
        ),
    )

    text = (response.text or "").strip() or "Sorry, I couldn't generate an answer for that one."
    usage = response.usage_metadata
    return {
        "answer": text,
        "sources": [(c.id, c.title, round(s, 3)) for c, s in hits],
        "usage": {
            "input_tokens": (usage.prompt_token_count or 0) if usage else 0,
            "output_tokens": (usage.candidates_token_count or 0) if usage else 0,
        },
    }


if __name__ == "__main__":
    import sys

    q = " ".join(sys.argv[1:]) or "What is a sliding window?"
    r = Retriever(load_chunks())
    print(f"{len(r.chunks)} chunks indexed")
    for c, s in r.search(q):
        print(f"  {c.id:<20} {s:.3f}  {c.title}")
    if os.environ.get("GEMINI_API_KEY"):
        print(answer(make_client(), r, q)["answer"])
