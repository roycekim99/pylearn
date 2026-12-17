"""
search over chunks: the retrieval half of RAG

RAG means you find the passages that relate to a question and give them to the
model with it. You should have done lesson 1. If the right passage is not
found, no model can quote it.
"""

import math
import re
from collections import Counter

from toolkit import section, note, demo, todo, check, summary, exercises_block

DOCS = {
    "billing.md": "Invoices are sent monthly. A refund takes five working days.",
    "access.md": "Reset your password from the login page. Accounts lock after five tries.",
    "travel.md": "Book trains two weeks ahead. Keep every receipt.",
}

# ===========================================================================
# 1. Chunk, keeping where each piece came from
# ===========================================================================
section("1. Chunk, keeping where each piece came from")


def chunks_of(docs: dict) -> list:
    return [(name, sentence) for name, body in docs.items()
            for sentence in re.split(r"(?<=\.)\s+", body)]


chunks = chunks_of(DOCS)
demo("len(chunks)")
demo("chunks[1]")                          # the file name is what you cite

# ===========================================================================
# 2. Embed and search
# ===========================================================================
section("2. Embed and search")


def embed(text: str) -> Counter:           # a sparse vector: word -> count
    return Counter(re.findall(r"[a-z]+", text.lower()))


def cosine(a: Counter, b: Counter) -> float:
    size = math.hypot(*a.values()) * math.hypot(*b.values())
    return sum(a[w] * b[w] for w in a) / size if size else 0.0


def search(question: str, k: int = 2) -> list:
    query = embed(question)
    scored = [(cosine(query, embed(body)), name, body) for name, body in chunks]
    return sorted(scored, reverse=True)[:k]


for score, name, body in search("how long does a refund take"):
    print(f"  {score:.2f}  {name:<11} {body}")
note("Embed each chunk once and store it. Here they are recomputed to stay short.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_window_chunks(words: list, size: int, overlap: int) -> list:
    """
    Cut words into lists of `size`, each starting size - overlap after the one
    before. Stop once a chunk reaches the end.
    ex_window_chunks(list("abcde"), 3, 1) -> [['a','b','c'], ['c','d','e']]
    """
    todo()


def ex_prompt(question: str, found: list) -> str:
    """
    found is a list of (file, text). Return one line "[n] file: text" for each,
    numbered from 1, then an empty line, then "Question: <question>".
    """
    todo()


def ex_bad_citations(answer: str, count: int) -> list:
    """
    Return, in order, the [n] numbers in `answer` that do not match any of the
    `count` passages you sent (numbered 1 to count).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("window_chunks", ex_window_chunks, [["a", "b", "c"], ["c", "d", "e"]], list("abcde"), 3, 1)
check("window_chunks short", ex_window_chunks, [["a"]], ["a"], 3, 1)
check("prompt", ex_prompt, "[1] a.md: x\n[2] b.md: y\n\nQuestion: why?",
      "why?", [("a.md", "x"), ("b.md", "y")])
check("bad_citations", ex_bad_citations, [3, 0], "See [1], [3] and [0].", 2)
summary()
