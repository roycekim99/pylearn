"""
tool use: letting the model call your function

You describe a function, the model asks to call it, your code runs it and
sends the result back. The model never runs anything itself. You should have
done lesson 1. Your code decides what a tool is allowed to do.
"""

import json

from fake_llm import FakeClient, reply, text, tool_use
from toolkit import section, note, demo, todo, check, summary, exercises_block

MODEL = "claude-sonnet-5-5"
STOCK = {"tea": 4, "mug": 0}

# ===========================================================================
# 1. Describe the tool
# ===========================================================================
section("1. Describe the tool")


def stock_level(item: str) -> int:
    return STOCK[item]


# The description is how the model decides when to use it. The schema is JSON
# Schema and says what arguments to send.
TOOLS = [{
    "name": "stock_level",
    "description": "How many of an item are in stock.",
    "input_schema": {"type": "object",
                     "properties": {"item": {"type": "string"}},
                     "required": ["item"]},
}]
print(json.dumps(TOOLS[0]["input_schema"]))

# ===========================================================================
# 2. One round
# ===========================================================================
section("2. One round")

client = FakeClient(reply(tool_use("call_1", "stock_level", item="tea")),
                    reply(text("There are 4 teas.")))
messages = [{"role": "user", "content": "How many teas?"}]
first = client.messages.create(model=MODEL, max_tokens=200, tools=TOOLS, messages=messages)
call = first.content[0]
demo("first.stop_reason")
demo("call.name, call.input")

# Send back the assistant turn as it was, then the result under the same id.
messages.append({"role": "assistant", "content": first.content})
messages.append({"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": call.id, "content": str(stock_level(**call.input))}]})
second = client.messages.create(model=MODEL, max_tokens=200, tools=TOOLS, messages=messages)
demo("second.content[0].text")
note("Treat the arguments as untrusted input, the same as a web form.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_tool_spec() -> dict:
    """
    Describe a tool "add" that needs two numbers, "a" and "b": the keys are
    name, description and input_schema (an object with number properties).
    """
    todo()


def ex_run_tool(call, registry: dict) -> dict:
    """
    Run registry[call.name](**call.input) and return the tool_result block:
    {"type": "tool_result", "tool_use_id": call.id, "content": str(result)}.
    If the name is unknown or the function raises, add "is_error": True and put
    the error message in content, so the model can try again.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def shape():
    spec = ex_tool_spec()
    schema = spec["input_schema"]
    return (spec["name"], bool(spec["description"]), schema["type"],
            sorted(schema["required"]), {p["type"] for p in schema["properties"].values()})


def ran(name, **arguments):
    return ex_run_tool(tool_use("c9", name, **arguments), {"stock_level": stock_level})


check("tool_spec", shape, ("add", True, "object", ["a", "b"], {"number"}))
check("run_tool", lambda: ran("stock_level", item="tea"),
      {"type": "tool_result", "tool_use_id": "c9", "content": "4"})
check("run_tool bad item", lambda: ran("stock_level", item="car")["is_error"], True)
check("run_tool unknown name", lambda: ran("delete_all")["is_error"], True)
summary()
