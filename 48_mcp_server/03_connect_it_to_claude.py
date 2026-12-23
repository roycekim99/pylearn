"""
connect your server to Claude

A host needs to know how to start your server: which program, with which
arguments. You should have done lesson 2. This is the step that turns a script
on your computer into something you can ask for in a chat.
"""

import json
import sys
from pathlib import Path

from toolkit import section, note, todo, check, summary, exercises_block

SERVER = Path(__file__).resolve().with_name("shop_server.py")

# ===========================================================================
# 1. Claude Desktop
# ===========================================================================
section("1. Claude Desktop")

# In Claude Desktop open Settings, then Developer, then Edit Config. That file
# is claude_desktop_config.json. Add your server, save, then quit the app
# completely and open it again.
#
# Both paths must be full paths, because the app does not start in your course
# folder and may not find the same python as your terminal does.
config = {"mcpServers": {"shop": {"command": sys.executable, "args": [str(SERVER)]}}}
print(json.dumps(config, indent=2))
note("That block is filled in for this computer. Then ask Claude:",
     "  which items in the shop are out of stock?")

# ===========================================================================
# 2. Claude Code
# ===========================================================================
section("2. Claude Code")

# One command does the same job. Everything after -- is how to start the server.
print(f'  claude mcp add shop -- "{sys.executable}" "{SERVER}"')
note("Inside Claude Code, /mcp shows whether it connected.")

# ===========================================================================
# 3. When it does not connect
# ===========================================================================
section("3. When it does not connect")

note("Run the two quoted paths yourself. The server should wait without an",
     "error. ModuleNotFoundError means that python does not have mcp.",
     "stdout belongs to the protocol, so send your own messages to stderr:",
     "  print('looking up tea', file=sys.stderr)")
note("A tool runs on your computer with your permissions. Give a model only",
     "what you would let it do without asking you first.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_entry(python: str, script: str) -> dict:
    """
    How to start one server: {"command": python, "args": [script]}.
    """
    todo()


def ex_add_server(config: dict, name: str, entry: dict) -> dict:
    """
    Return a new config with the server added under "mcpServers". Keep the
    other servers and settings, and do not change the dict you were given.
    """
    todo()


def ex_relative_paths(config: dict) -> list:
    """
    Return the sorted names of servers whose command, or first argument ending
    in ".py", is not a full path. Hint: PurePosixPath(...).is_absolute(), and
    for this exercise all paths look like macOS or Linux paths.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def added():
    old = {"theme": "dark", "mcpServers": {"a": {"command": "/bin/a", "args": []}}}
    new = ex_add_server(old, "b", {"command": "/bin/b", "args": []})
    return sorted(new["mcpServers"]), new["theme"], sorted(old["mcpServers"])


check("entry", ex_entry, {"command": "/usr/bin/python3", "args": ["/s.py"]},
      "/usr/bin/python3", "/s.py")
check("add_server", added, (["a", "b"], "dark", ["a"]))
check("add_server empty", ex_add_server, {"mcpServers": {"b": {}}}, {}, "b", {})
check("relative_paths", ex_relative_paths, ["bare", "script"], {"mcpServers": {
    "good": {"command": "/usr/bin/python3", "args": ["-u", "/home/me/s.py"]},
    "script": {"command": "/usr/bin/python3", "args": ["s.py"]},
    "bare": {"command": "python3", "args": ["/home/me/s.py"]}}})
summary()
