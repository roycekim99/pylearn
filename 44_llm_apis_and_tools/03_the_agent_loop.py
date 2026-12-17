"""
the agent loop: call tools until done, then stop

An agent is a loop: ask the model, run the tools it wants, send the results,
repeat. You should have done lesson 2. The part that keeps it safe is the
limit on how many times the loop may go round.
"""

from fake_llm import FakeClient, reply, text, tool_use
from toolkit import section, note, demo, todo, check, summary, exercises_block

MODEL = "claude-sonnet-5-5"

# ===========================================================================
# 1. The loop
# ===========================================================================
section("1. The loop")


def agent(client, task: str, tools: dict, max_steps: int = 5) -> str:
    messages = [{"role": "user", "content": task}]
    for step in range(max_steps):
        response = client.messages.create(model=MODEL, max_tokens=500, messages=messages)
        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")
        messages.append({"role": "assistant", "content": response.content})
        results = []
        for call in (b for b in response.content if b.type == "tool_use"):
            print(f"  step {step + 1}: {call.name}({call.input})")
            results.append({"type": "tool_result", "tool_use_id": call.id,
                            "content": str(tools[call.name](**call.input))})
        messages.append({"role": "user", "content": results})   # all in one message
    return "stopped: step limit reached"


TOOLS = {"add": lambda a, b: a + b, "double": lambda x: x * 2}
client = FakeClient(reply(tool_use("1", "add", a=2, b=3)),
                    reply(tool_use("2", "double", x=5)),
                    reply(text("The answer is 10.")))
demo("agent(client, 'add 2 and 3, then double it', TOOLS)")

# ===========================================================================
# 2. The limit
# ===========================================================================
section("2. The limit")

stuck = FakeClient(*[reply(tool_use(str(n), "double", x=n)) for n in range(20)])
demo("agent(stuck, 'never finishes', TOOLS, max_steps=3)")
note("Real agents also cap tokens and money, and ask a person before risky tools.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_agent(client, task: str, tools: dict, token_budget: int) -> tuple:
    """
    The loop above, but stop on tokens. After each reply add input_tokens and
    output_tokens to a total. Return (final text, total) when the model is
    done. If the total goes over token_budget first, return ("over budget",
    total) without running that reply's tools.
    """
    todo()


def ex_needs_approval(calls: list, risky: set) -> list:
    """Return the ids of the tool_use blocks whose name is in `risky`."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def budgeted(budget):
    ran = []
    fake = FakeClient(reply(tool_use("1", "ping"), input_tokens=40, output_tokens=10),
                      reply(text("done"), input_tokens=60, output_tokens=10))
    result = ex_agent(fake, "go", {"ping": lambda: ran.append(1)}, budget)
    return result, len(ran)


check("agent finishes", budgeted, (("done", 120), 1), 1000)
check("agent over budget", budgeted, (("over budget", 50), 0), 30)
check("needs_approval", ex_needs_approval, ["b"],
      [tool_use("a", "read"), tool_use("b", "delete")], {"delete"})
summary()
