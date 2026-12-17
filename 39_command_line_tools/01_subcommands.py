"""
subcommands: one tool, several verbs

Tools like git have verbs: `git add`, `git log`. argparse calls them
subparsers. You should have done 14_stdlib_tour/06_argparse_and_cli.py. A
tool with clear verbs and good errors needs very little documentation.
"""

import argparse
import contextlib
import io

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Subparsers
# ===========================================================================
section("1. Subparsers")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="notes", description="Keep short notes.")
    verbs = parser.add_subparsers(dest="verb", required=True)
    add = verbs.add_parser("add", help="save a note")
    add.add_argument("text")
    add.add_argument("--tag", action="append", default=[], help="repeatable")
    show = verbs.add_parser("list", help="print notes")
    show.add_argument("--limit", type=int, default=10)
    return parser


# parse_args takes a list, so you can try command lines without a shell.
args = build_parser().parse_args(["add", "buy tea", "--tag", "home", "--tag", "today"])
demo("args.verb")
demo("args.text")
demo("args.tag")
demo("build_parser().parse_args(['list', '--limit', '3']).limit")    # an int already

# ===========================================================================
# 2. What a mistake looks like
# ===========================================================================
section("2. What a mistake looks like")

# On bad input argparse prints usage to stderr and exits with code 2.
# Here we catch both so the lesson can show you.
captured = io.StringIO()
try:
    with contextlib.redirect_stderr(captured):
        build_parser().parse_args(["list", "--limit", "lots"])
except SystemExit as stop:
    print(f"  exit code {stop.code}")
    print("  " + captured.getvalue().strip().replace("\n", "\n  "))

# type= can be any function. Raise ArgumentTypeError to explain the problem.
# ===========================================================================
# 3. Your own types
# ===========================================================================
section("3. Your own types")


def port(text: str) -> int:
    value = int(text)
    if not 1 <= value <= 65535:
        raise argparse.ArgumentTypeError(f"{value} is not a port number")
    return value


demo("port('8080')")
demo("port('99999')")
note("Put the check in type= and the rest of your code can trust the value.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_positive_int(text: str) -> int:
    """
    A type= function: return int(text) if it is above 0, else raise
    argparse.ArgumentTypeError.
    ex_positive_int("3") -> 3
    """
    todo()


def ex_parse_todo(argv: list) -> tuple:
    """
    Build a parser with two subcommands, `add TITLE [--urgent]` and `done ID`
    (ID is an int), parse argv and return a tuple:
    ("add", title, urgent) or ("done", id).
    ex_parse_todo(["add", "call", "--urgent"]) -> ('add', 'call', True)
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def rejects(text):
    try:
        ex_positive_int(text)
    except argparse.ArgumentTypeError:
        return True
    return False


check("positive_int", ex_positive_int, 3, "3")
check("positive_int rejects 0", rejects, True, "0")
check("parse add", ex_parse_todo, ("add", "call", True), ["add", "call", "--urgent"])
check("parse add plain", ex_parse_todo, ("add", "call", False), ["add", "call"])
check("parse done", ex_parse_todo, ("done", 4), ["done", "4"])
summary()
