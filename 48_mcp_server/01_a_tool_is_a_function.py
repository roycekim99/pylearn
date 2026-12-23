"""
what MCP says on the wire

An MCP server offers tools, and a tool is a function with a description. A
client asks which tools there are and then asks for one to be run. You should
have done chapter 44. Seeing the messages makes the SDK easy to debug.
"""

import inspect
import json

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Who talks to whom
# ===========================================================================
section("1. Who talks to whom")

note("Host: the app you use, such as Claude Desktop.",
     "Client: the part of the host that speaks MCP.",
     "Server: your program. It has the tools.",
     "With the stdio transport the host starts your program and they send",
     "one JSON message per line through stdin and stdout.")

# ===========================================================================
# 2. Asking for the list
# ===========================================================================
section("2. Asking for the list")

# The messages are JSON-RPC: a request has an id and a method, and the answer
# carries the same id. A real client also says hello first; the SDK does that.
ask = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}


def greet(name: str) -> str:
    """Say hello to someone."""
    return f"hello {name}"


# A function already knows its own name, docstring and type hints.
demo("greet.__name__, inspect.getdoc(greet)")
demo("list(inspect.signature(greet).parameters)")

answer = {"jsonrpc": "2.0", "id": 1, "result": {"tools": [{
    "name": "greet",
    "description": "Say hello to someone.",
    "inputSchema": {"type": "object",
                    "properties": {"name": {"type": "string"}},
                    "required": ["name"]},
}]}}
print(json.dumps(answer))
note("inputSchema is JSON Schema, the same idea as input_schema in chapter 44.")

# ===========================================================================
# 3. Calling a tool
# ===========================================================================
section("3. Calling a tool")

call = {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
        "params": {"name": "greet", "arguments": {"name": "Ada"}}}
text = greet(**call["params"]["arguments"])
result = {"content": [{"type": "text", "text": text}], "isError": False}
demo("{'jsonrpc': '2.0', 'id': call['id'], 'result': result}")
note("A tool that fails still answers, with isError true, so the model can",
     "read what went wrong.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_request(number: int, method: str, params: dict | None = None) -> dict:
    """
    Build a JSON-RPC request. Leave "params" out when there are none.
    ex_request(1, "tools/list") -> {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
    """
    todo()


def ex_describe(function) -> dict:
    """
    Return {"name", "description", "inputSchema"} for a function whose
    parameters are all str and have no defaults. Each property is
    {"type": "string"} and every parameter is required, in order.
    """
    todo()


def ex_handle(message: dict, registry: dict) -> dict:
    """
    Answer a tools/call request: run registry[name](**arguments) and return
    {"jsonrpc": "2.0", "id": <same id>, "result": {"content": [{"type": "text",
    "text": str(value)}], "isError": False}}. If the name is unknown or the
    function raises, the text is the error message and isError is True.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def move(source: str, target: str) -> str:
    """Move a file."""
    return f"{source} -> {target}"


def handled(name, **arguments):
    message = ex_request(7, "tools/call", {"name": name, "arguments": arguments})
    out = ex_handle(message, {"move": move})
    return out["id"], out["result"]["isError"], out["result"]["content"][0]["text"]


check("request", ex_request, {"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
      1, "tools/list")
check("request params", lambda: ex_request(2, "tools/call", {"name": "x"})["params"],
      {"name": "x"})
check("describe", ex_describe, {
    "name": "move", "description": "Move a file.",
    "inputSchema": {"type": "object",
                    "properties": {"source": {"type": "string"}, "target": {"type": "string"}},
                    "required": ["source", "target"]}}, move)
check("handle", lambda: handled("move", source="a", target="b"), (7, False, "a -> b"))
check("handle unknown", lambda: handled("delete")[1], True)
check("handle bad arguments", lambda: handled("move", source="a")[1], True)
summary()
