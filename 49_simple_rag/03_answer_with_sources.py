"""
answer with sources, the whole system

Now the passages go to a model, which writes the answer and says which passage
it used. You should have done lesson 2 and chapter 44. A RAG system people can
trust shows its sources and admits when it has none.
"""

import os
import re

from offline_model import OfflineModel
from rag import answer, build_prompt, index, load_chunks, retrieve
from toolkit import section, note, demo, todo, check, summary, exercises_block, need

db = index(load_chunks())

# ===========================================================================
# 1. The prompt
# ===========================================================================
section("1. The prompt")

found = retrieve(db, "how long does a refund take", k=1)
print(build_prompt("how long does a refund take", found))
note("The model sees only this. A wrong passage here means a wrong answer.")

# ===========================================================================
# 2. Ask
# ===========================================================================
section("2. Ask")

model = OfflineModel()                       # stands in for the real model
print(answer(db, "how long does a refund take", model))
demo("len(model.requests)")
print(answer(db, "do you sell boats", model))
demo("len(model.requests)")                  # still 1: nothing was sent
note("No passage, no model call. That saves money and stops a made up answer.")

# ===========================================================================
# 3. A real model (optional)
# ===========================================================================
section("3. A real model (optional)")

if os.environ.get("PYLEARN_LIVE") and os.environ.get("ANTHROPIC_API_KEY"):
    anthropic = need("anthropic")
    if anthropic:
        print(answer(db, "my account is locked, what now?", anthropic.Anthropic()))
else:
    note("Skipped. See the README to turn it on. It is billed to your key.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_cited(reply: str, found: list) -> list:
    """
    found is what retrieve() returns: (score, source, body). Return the sources
    the reply cites as [1], [2], ..., each once, in the order first cited.
    Ignore numbers that match no passage.
    """
    todo()


def ex_grounded(reply: str, count: int) -> bool:
    """
    True when the reply cites at least one passage and every [n] is between 1
    and count.
    """
    todo()


def ex_rag(store, question: str, client) -> tuple:
    """
    Put it together. retrieve() from the store. If nothing is found, return
    ("I do not know.", []) without calling the model. Otherwise send
    build_prompt(...) to client.messages.create (model=, max_tokens=,
    messages=) and return (the reply text, ex_cited(text, found)).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

FOUND = [(0.9, "a.md", "x"), (0.5, "b.md", "y")]


def ran(question):
    client = OfflineModel()
    text, sources = ex_rag(db, question, client)
    return "five working days" in text, sources, len(client.requests)


check("cited", ex_cited, ["b.md", "a.md"], "Yes [2], and [1] [2] [7].", FOUND)
check("grounded", ex_grounded, True, "Yes [1].", 2)
check("grounded none", ex_grounded, False, "Yes.", 2)
check("grounded made up", ex_grounded, False, "Yes [1] [3].", 2)
check("rag", lambda: ran("how long does a refund take"), (True, ["billing.md"], 1))
check("rag does not know", lambda: ran("do you sell boats"), (False, [], 0))
summary()
