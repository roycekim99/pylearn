"""
A small RAG system: chunk, embed, store, retrieve, answer. Standard library only.

    python3 rag.py "how long does a refund take"
    PYLEARN_LIVE=1 python3 rag.py "my account is locked"     # needs your API key
    PYLEARN_REAL_EMBEDDINGS=1 python3 rag.py "I want my money back"

The lessons walk through it one step at a time. `embed` and the model are
arguments, so you can swap either one without touching the rest.
"""

import hashlib
import json
import math
import os
import re
import sqlite3
import sys
from pathlib import Path

from offline_model import OfflineModel

HANDBOOK = Path(__file__).resolve().parent / "handbook"
MODEL = "claude-sonnet-5-6"
BUCKETS = 512
# Very common words say nothing about the subject, so they are left out.
COMMON = set("a an and are at be can do does for from how i in is it my of on or "
             "the to what when where which with you your".split())


# 1. Chunk: one paragraph is one chunk, and it remembers its file.
def load_chunks(folder: Path = HANDBOOK) -> list:
    chunks = []
    for path in sorted(folder.glob("*.md")):
        for block in path.read_text(encoding="utf-8").split("\n\n"):
            body = "\n".join(line for line in block.splitlines()
                             if not line.startswith("#")).strip()
            if body:
                chunks.append((path.name, body))
    return chunks


def words(text: str) -> list:
    # Dropping a final "s" lets "refunds" match "refund".
    return [w.removesuffix("s") for w in re.findall(r"[a-z]+", text.lower()) if w not in COMMON]


# 2. Embed: each word adds 1 to one of BUCKETS places, then the list is scaled
# to length 1. It runs on your computer and matches words, not meanings.
def embed(texts: list) -> list:
    vectors = []
    for text in texts:
        vector = [0.0] * BUCKETS
        for word in words(text):
            # hashlib, because Python's hash() changes from one run to the next.
            vector[int(hashlib.md5(word.encode()).hexdigest(), 16) % BUCKETS] += 1
        vectors.append(unit(vector))
    return vectors


def unit(vector: list) -> list:
    length = math.hypot(*vector)
    return [x / length for x in vector] if length else list(vector)


# Optional: a trained model that matches meanings, running on your computer
# (python3 -m pip install fastembed). Its scores are higher than the word
# counts' for everything, so it needs a higher floor.
REAL_FLOOR = 0.6


def real_embedder():
    from fastembed import TextEmbedding
    model = TextEmbedding("BAAI/bge-small-en-v1.5")     # downloads once
    return lambda texts: list(model.embed(texts))


# 3. Store: SQLite is one file (or ":memory:") and comes with Python.
def index(chunks: list, path: str = ":memory:", embed=embed) -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS chunks (source TEXT, body TEXT, vector TEXT)")
    db.execute("DELETE FROM chunks")             # indexing again replaces the old rows
    vectors = embed([body for _, body in chunks])
    db.executemany("INSERT INTO chunks VALUES (?, ?, ?)",
                   [(source, body, json.dumps(list(map(float, v))))
                    for (source, body), v in zip(chunks, vectors, strict=True)])
    db.commit()
    return db


# 4. Retrieve: both vectors have length 1, so their dot product is the cosine.
def retrieve(db, question: str, k: int = 2, min_score: float = 0.2, embed=embed) -> list:
    query = embed([question])[0]
    scored = [(sum(a * b for a, b in zip(query, json.loads(vector))), source, body)
              for source, body, vector in db.execute("SELECT source, body, vector FROM chunks")]
    return [row for row in sorted(scored, reverse=True)[:k] if row[0] >= min_score]


# 5. Answer: give the model the passages and ask it to cite them.
def build_prompt(question: str, found: list) -> str:
    passages = "\n".join(f"[{n}] {source}: {body}" for n, (_, source, body) in enumerate(found, 1))
    return ("Answer using only these passages and cite them like [1]. "
            "If they do not answer it, say you do not know.\n\n"
            f"{passages}\n\nQuestion: {question}")


def answer(db, question: str, client, **search) -> str:
    found = retrieve(db, question, **search)
    if not found:                                # nothing to quote, so do not ask
        return "I do not know. Nothing in the handbook is about that."
    reply = client.messages.create(
        model=MODEL, max_tokens=300,
        messages=[{"role": "user", "content": build_prompt(question, found)}])
    text = "".join(block.text for block in reply.content if block.type == "text")
    sources = sorted({source for _, source, _ in found})
    return f"{text}\n(passages from: {', '.join(sources)})"


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "how long does a refund take"
    search = {}
    if os.environ.get("PYLEARN_REAL_EMBEDDINGS"):
        search = {"embed": real_embedder(), "min_score": REAL_FLOOR}
    if os.environ.get("PYLEARN_LIVE") and os.environ.get("ANTHROPIC_API_KEY"):
        import anthropic
        model = anthropic.Anthropic()
    else:
        model = OfflineModel()
    db = index(load_chunks(), embed=search.get("embed", embed))
    print(answer(db, question, model, **search))
