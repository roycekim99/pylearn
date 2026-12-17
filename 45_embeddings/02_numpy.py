"""
numpy: the same arithmetic on a whole table at once

numpy stores numbers in compact arrays and does the loops in C. You should
have done lesson 1. Comparing a question with 100,000 chunks is one line here
and far quicker than a Python loop.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

np = need("numpy")

# ===========================================================================
# 1. Arrays
# ===========================================================================
section("1. Arrays")

if np:
    docs = np.array([[1.0, 0.0, 0.0],
                     [1.0, 1.0, 0.0],
                     [0.0, 0.0, 2.0]])
    demo("docs.shape")                    # (rows, columns)
    demo("docs[1]")
    demo("docs * 10")                     # every element, no loop
    demo("docs.sum(axis=0)")              # down the columns
    demo("docs.sum(axis=1)")              # across each row

# ===========================================================================
# 2. Matrix times vector: every score at once
# ===========================================================================
section("2. Matrix times vector: every score at once")

if np:
    query = np.array([1.0, 1.0, 0.0])
    lengths = np.linalg.norm(docs, axis=1)
    unit = docs / lengths[:, None]        # [:, None] makes it one column
    scores = unit @ (query / np.linalg.norm(query))
    demo("scores.round(3)")
    demo("np.argsort(-scores)")           # row numbers, best first
note("Store the rows already normalized and each search is one multiplication.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_top_k(scores: list, k: int) -> list:
    """
    Plain Python: the indexes of the k highest scores, best first.
    ex_top_k([0.1, 0.9, 0.5], 2) -> [1, 2]
    """
    todo()


def ex_is_unit(vector: list) -> bool:
    """Plain Python: is the length within 0.001 of 1?"""
    todo()


def ex_normalize_rows(matrix):
    """numpy: return the matrix with every row scaled to length 1. No loops."""
    todo()


def ex_search(matrix, query, k: int) -> list:
    """numpy: row numbers of the k rows with the highest cosine to query."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("top_k", ex_top_k, [1, 2], [0.1, 0.9, 0.5], 2)
check("is_unit", lambda: (ex_is_unit([0.6, 0.8]), ex_is_unit([1, 1])), (True, False))
if np:
    check("normalize_rows", lambda: ex_normalize_rows(np.array([[3.0, 4.0], [0.0, 2.0]])).tolist(),
          [[0.6, 0.8], [0.0, 1.0]])
    check("search", lambda: list(ex_search(np.array([[5.0, 0], [1, 1], [0, 1]]),
                                           np.array([0.0, 1]), 2)), [2, 1])
else:
    skip("normalize_rows, search", "need numpy")
summary()
