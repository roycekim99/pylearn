"""
messages: ask a model and read the answer

A request names a model, a limit on output tokens and the conversation so far.
You should know dicts and lists (Chapter 03). The API remembers nothing, so
your program sends the whole conversation each time.
"""

import os

from fake_llm import FakeClient, reply, text
from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

MODEL = "claude-sonnet-5-5"

# ===========================================================================
# 1. One request
# ===========================================================================
section("1. One request")

client = FakeClient(reply(text("A queue is first in, first out."), input_tokens=14))
response = client.messages.create(
    model=MODEL,
    max_tokens=200,                       # the most the answer may use
    system="Answer in one sentence.",     # standing instructions
    messages=[{"role": "user", "content": "What is a queue?"}],
)
demo("response.content[0].type")
demo("response.content[0].text")
demo("response.stop_reason")              # 'max_tokens' would mean cut off
demo("response.usage.input_tokens, response.usage.output_tokens")

# ===========================================================================
# 2. A conversation is a list you keep
# ===========================================================================
section("2. A conversation is a list you keep")

client = FakeClient(reply(text("Hi Ada.")), reply(text("You said Ada.")))
history = []
for line in ("I am Ada.", "What is my name?"):
    history.append({"role": "user", "content": line})
    answer = client.messages.create(model=MODEL, max_tokens=50, messages=history)
    history.append({"role": "assistant", "content": answer.content[0].text})
demo("len(client.requests[0]['messages'])")
demo("len(client.requests[1]['messages'])")    # it grows every turn
note("Tokens are billed for everything you send, so long histories cost more.")

# ===========================================================================
# 3. The real client (only if you ask for it)
# ===========================================================================
section("3. The real client")

anthropic = need("anthropic")
if anthropic and os.environ.get("PYLEARN_LIVE") == "1" and os.environ.get("ANTHROPIC_API_KEY"):
    try:
        live = anthropic.Anthropic()      # reads ANTHROPIC_API_KEY itself
        answer = live.messages.create(model=MODEL, max_tokens=50,
                                      messages=[{"role": "user", "content": "Say hello."}])
        print(" ", " ".join(b.text for b in answer.content if b.type == "text"))
    except anthropic.AnthropicError as error:
        skip("live call", f"the API call failed ({type(error).__name__})")
elif anthropic:
    skip("live call", "needs ANTHROPIC_API_KEY and PYLEARN_LIVE=1")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_ask(client, question: str) -> str:
    """
    Send `question` as one user message with model MODEL and max_tokens 300.
    Return all the text blocks of the answer joined together.
    """
    todo()


def ex_cost(usage, input_price: float, output_price: float) -> float:
    """Prices are per million tokens. Return the cost of one reply."""
    todo()


def ex_trim(history: list, keep: int) -> list:
    """
    Return the last `keep` messages, then drop from the front until the first
    one has role "user", because a conversation starts with the user.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def asked():
    fake = FakeClient(reply(text("par"), text("is")))
    answer = ex_ask(fake, "Capital of France?")
    sent = fake.requests[0]
    return answer, sent["model"], sent["max_tokens"], sent["messages"]


H = [{"role": r, "content": str(i)}
     for i, r in enumerate(["user", "assistant", "user", "assistant", "user"])]

check("ask", asked, ("paris", MODEL, 300, [{"role": "user", "content": "Capital of France?"}]))
check("cost", lambda: round(ex_cost(reply(input_tokens=1000, output_tokens=500).usage, 2, 10), 6),
      0.007)
check("trim", ex_trim, H[2:], H, 4)
check("trim keeps all", ex_trim, H, H, 10)
summary()
