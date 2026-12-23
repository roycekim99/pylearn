"""
store the vectors and retrieve the closest chunks

Embedding takes time, so you do it once and keep the result. Each question is
then one embedding and one read of the store. You should have done lesson 1
and know a little SQL (Chapter 42 helps). This is the "R" in RAG.
"""

import json
import sqlite3

from rag import index, load_chunks, retrieve
from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Store
# ===========================================================================
section("1. Store")

# ":memory:" lasts as long as the program. Give index() a file name such as
# "handbook.sqlite3" and the rows are still there tomorrow.
#
# Tomorrow, open it with sqlite3.connect("handbook.sqlite3") and pass that to
# retrieve(). Call index() again only when the documents or the embedder
# change, because it embeds every chunk again.
db = index(load_chunks())
demo("db.execute('SELECT count(*) FROM chunks').fetchone()[0]")
demo("db.execute('SELECT source, body FROM chunks').fetchone()")
note("The vector is stored beside the text as JSON.")

# ===========================================================================
# 2. Retrieve
# ===========================================================================
section("2. Retrieve")

for question in ["how long does a refund take", "my account is locked", "do you sell boats"]:
    print(f"  {question}?")
    for score, source, body in retrieve(db, question):
        print(f"    {score:.2f}  {source:<11} {body[:48]}")
note("The boat question got nothing: every score was under min_score. Without",
     "that floor you always get k chunks, however unrelated they are.",
     "This reads every row, which is fine for thousands. A vector database",
     "does the same job for millions.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_save(db, rows: list) -> None:
    """
    Make a table notes(source TEXT, body TEXT, vector TEXT) and insert every
    (source, body, vector) row, with the vector as JSON. Use ? placeholders.
    """
    todo()


def ex_load(db, source: str) -> list:
    """
    Return [(body, vector)] for one source, with each vector a list again. Ask
    the database for those rows only.
    """
    todo()


def ex_best(query: list, rows: list, k: int, floor: float) -> list:
    """
    rows are (body, vector) pairs, all vectors of length 1. Return up to k
    bodies with a dot product of at least `floor` with query, best first.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def round_trip():
    store = sqlite3.connect(":memory:")
    ex_save(store, [("a.md", "it's one", [1.0, 0.0]), ("b.md", "two", [0.0, 1.0])])
    return ex_load(store, "a.md"), json.loads(store.execute("SELECT vector FROM notes").fetchone()[0])


ROWS = [("far", [0.0, 1.0]), ("near", [1.0, 0.0]), ("middle", [0.6, 0.8])]
check("save and load", round_trip, ([("it's one", [1.0, 0.0])], [1.0, 0.0]))
check("best", ex_best, ["near", "middle"], [1.0, 0.0], ROWS, 2, 0.5)
check("best floor", ex_best, ["near"], [1.0, 0.0], ROWS, 3, 0.9)
check("best none", ex_best, [], [-1.0, 0.0], ROWS, 3, 0.5)
summary()
