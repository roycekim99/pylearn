"""
vectors and cosine similarity, by hand

A vector here is a list of floats, and cosine similarity says how closely two
of them point the same way. You should know zip and sum (Chapter 03). This
one number decides which documents a RAG system shows the model.
"""

import math

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Text to numbers
# ===========================================================================
section("1. Text to numbers")

VOCABULARY = ["invoice", "refund", "password", "login"]


def embed(text: str) -> list:
    """A toy embedding: how often each vocabulary word appears."""
    words = text.lower().split()
    return [float(words.count(term)) for term in VOCABULARY]


demo("embed('refund the invoice invoice')")
note("A real model returns hundreds or thousands of numbers that capture meaning,",
     "so 'money back' would land near 'refund'. Word counts cannot do that.")

# ===========================================================================
# 2. Dot product, length, cosine
# ===========================================================================
section("2. Dot product, length, cosine")


def dot(a, b) -> float:
    return sum(x * y for x, y in zip(a, b, strict=True))   # strict: same length


def cosine(a, b) -> float:
    size = math.sqrt(dot(a, a)) * math.sqrt(dot(b, b))
    return dot(a, b) / size if size else 0.0


question = embed("refund invoice")
demo("cosine(question, embed('invoice refund'))")       # same direction: 1.0
demo("cosine(question, embed('refund refund'))")
demo("cosine(question, embed('password login'))")       # nothing shared: 0.0
demo("cosine(question, embed('hello'))")                # a zero vector

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_normalize(vector: list) -> list:
    """
    Scale the vector to length 1. A zero vector stays as it is.
    ex_normalize([3, 4]) -> [0.6, 0.8]
    """
    todo()


def ex_nearest(query: list, vectors: list) -> int:
    """Return the index of the vector with the highest cosine to query."""
    todo()


def ex_average(vectors: list) -> list:
    """The element by element mean of the vectors (all the same length)."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("normalize", lambda: [round(x, 3) for x in ex_normalize([3, 4])], [0.6, 0.8])
check("normalize zero", ex_normalize, [0, 0], [0, 0])
check("nearest", ex_nearest, 1, [1, 1], [[1, 0], [2, 2], [0, 1]])
check("average", ex_average, [2.0, 3.0], [[1, 2], [3, 4]])
summary()
