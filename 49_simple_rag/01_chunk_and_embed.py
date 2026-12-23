"""
chunk the documents and embed them

The first half of RAG prepares your documents: cut them into small pieces and
turn each piece into a vector. Open rag.py beside this file. You should have
done chapter 45. A bad cut hides the answer from every later step.
"""

import os

from rag import HANDBOOK, embed, load_chunks, words
from toolkit import section, note, demo, todo, check, summary, exercises_block, need

# ===========================================================================
# 1. Chunk
# ===========================================================================
section("1. Chunk")

chunks = load_chunks()
demo("sorted(p.name for p in HANDBOOK.glob('*.md'))")
demo("len(chunks)")
demo("chunks[0]")                  # the file name travels with the text
note("One paragraph per chunk. A whole file would bury the answer, and single",
     "words would lose what they were about.")

# ===========================================================================
# 2. Embed
# ===========================================================================
section("2. Embed")

demo("words('How long do refunds take?')")
vector = embed(["a refund takes five days"])[0]
demo("len(vector)")
demo("[round(x, 2) for x in vector if x]")       # one number for each word kept


def likeness(a: str, b: str) -> float:
    left, right = embed([a, b])
    return round(sum(x * y for x, y in zip(left, right)), 2)


demo("likeness('refund', 'refunds take five days')")
demo("likeness('money back', 'refunds take five days')")   # 0.0: no shared word
note("This embedding only sees words. A trained model sees meanings.")

# ===========================================================================
# 3. The same with a real local model (optional)
# ===========================================================================
section("3. The same with a real local model (optional)")

if os.environ.get("PYLEARN_REAL_EMBEDDINGS"):
    fastembed = need("fastembed")
    if fastembed:
        model = fastembed.TextEmbedding("BAAI/bge-small-en-v1.5")
        money, refund, train = model.embed(["money back", "a refund takes five days",
                                            "book a train"])
        demo("len(money)")
        demo("round(float(money @ refund), 2), round(float(money @ train), 2)")
else:
    note("Skipped. See the README to turn it on: no key, one download.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_paragraphs(text: str) -> list:
    """
    Split on blank lines and return the stripped paragraphs, without empty ones
    and without headings (lines that start with "#").
    ex_paragraphs("# T\\n\\none\\n\\ntwo") -> ["one", "two"]
    """
    todo()


def ex_pack(sentences: list, limit: int) -> list:
    """
    Join neighbouring sentences with a space into chunks of at most `limit`
    characters. A sentence longer than `limit` is a chunk on its own.
    ex_pack(["aa.", "bb.", "cc."], 7) -> ["aa. bb.", "cc."]
    """
    todo()


def ex_count_vector(text: str, vocabulary: list) -> list:
    """
    One number per vocabulary word: how often words(text) has it. Then scale
    the list to length 1, and leave a list of zeros as it is.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("paragraphs", ex_paragraphs, ["one", "two"], "# T\n\none\n\n\n\n## S\ntwo\n")
check("pack", ex_pack, ["aa. bb.", "cc."], ["aa.", "bb.", "cc."], 7)
check("pack long", ex_pack, ["a long one.", "b."], ["a long one.", "b."], 5)
check("pack nothing", ex_pack, [], [], 5)
check("count_vector", lambda: ex_count_vector("Refunds, train, train, train, train",
                                              ["refund", "password", "train"]),
      lambda v: [round(x, 2) for x in v] == [0.24, 0.0, 0.97])
check("count_vector zero", ex_count_vector, [0, 0], "hello", ["refund", "train"])
summary()
