"""
settings and testing: a main() you can call

A good tool takes a setting from the flag first, then from the environment,
then from a default, and its main function returns an exit code. You should
have done lessons 1 and 2. Both habits make the tool testable.
"""

import argparse
import contextlib
import io
import os

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Flag, then environment, then default
# ===========================================================================
section("1. Flag, then environment, then default")


def region(flag: str | None, env: dict) -> str:
    return flag or env.get("NOTES_REGION") or "eu"


demo("region(None, {})")
demo("region(None, {'NOTES_REGION': 'us'})")
demo("region('ap', {'NOTES_REGION': 'us'})")
demo("os.environ.get('NOTES_REGION')")    # None unless you exported it
note("Secrets such as API keys come from the environment, never from a flag:",
     "flags show up in shell history and in the process list.")

# ===========================================================================
# 2. main(argv, env) -> int
# ===========================================================================
section("2. main(argv, env) -> int")


# Nothing here reads sys.argv or os.environ directly, so a test controls both.
def main(argv: list, env: dict) -> int:
    parser = argparse.ArgumentParser(prog="whereami")
    parser.add_argument("--region")
    args = parser.parse_args(argv)
    print(region(args.region, env))
    return 0


# The last two lines of the real file would be:
#     if __name__ == "__main__":
#         sys.exit(main(sys.argv[1:], dict(os.environ)))

# ===========================================================================
# 3. Testing it
# ===========================================================================
section("3. Testing it")

captured = io.StringIO()
with contextlib.redirect_stdout(captured):
    code = main(["--region", "ap"], {})
demo("code")
demo("captured.getvalue()")
note("That is a whole test: give arguments, check the exit code and the output.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_timeout(flag, env: dict) -> float:
    """
    Pick the timeout: `flag` if it is not None, else float(env["TOOL_TIMEOUT"])
    if set, else 10.0. A flag of 0 counts as set.
    ex_timeout(None, {"TOOL_TIMEOUT": "2.5"}) -> 2.5
    """
    todo()


def ex_greet_main(argv: list, env: dict) -> int:
    """
    A whole tool: `greet [NAME] [--shout]`. NAME defaults to env["GREET_NAME"],
    then "friend". Print "hello NAME" (upper case with --shout) and return 0.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def run_greet(argv, env):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = ex_greet_main(argv, env)
    return code, out.getvalue()


check("timeout env", ex_timeout, 2.5, None, {"TOOL_TIMEOUT": "2.5"})
check("timeout flag 0", ex_timeout, 0, 0, {"TOOL_TIMEOUT": "2.5"})
check("timeout default", ex_timeout, 10.0, None, {})
check("greet default", run_greet, (0, "hello friend\n"), [], {})
check("greet env", run_greet, (0, "hello sam\n"), [], {"GREET_NAME": "sam"})
check("greet shout", run_greet, (0, "HELLO ADA\n"), ["ada", "--shout"], {"GREET_NAME": "sam"})
summary()
