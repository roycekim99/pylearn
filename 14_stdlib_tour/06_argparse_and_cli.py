"""
argparse: real command-line interfaces

Every script eventually grows flags. argparse turns a declaration of your
arguments into parsing, type conversion, validation, --help text and proper
exit codes. This lesson covers positionals, options, types, choices,
defaults, store_true, counting flags, subcommands and exit codes. You should
know functions, dicts and exceptions.
Why it matters: `python backup.py --dry-run storage-01` is how your tools get used
by future-you and by cron.
"""

import argparse
import contextlib
import io
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A parser, a positional, an option
# ===========================================================================
section("1. A parser, a positional, an option")

# NOTE: every parse below passes an explicit LIST. In a real script you call
# parser.parse_args() with no arguments and it reads sys.argv[1:]. Passing a
# list is also exactly how you unit-test a CLI.
parser = argparse.ArgumentParser(prog="hostctl", description="Poke at lab hosts.")
parser.add_argument("host", help="hostname to act on")                 # positional: required
parser.add_argument("--port", "-p", type=int, default=22, help="ssh port (default: %(default)s)")
parser.add_argument("--verbose", "-v", action="store_true", help="chatty output")

args = parser.parse_args(["storage-01"])
demo("args")                            # a Namespace: attributes named after the arguments
demo("args.host, args.port, args.verbose")
demo("vars(parser.parse_args(['storage-01', '-p', '2222', '-v']))")
demo("parser.parse_args(['storage-01', '--port=2222']).port")
# Bad input makes argparse print usage to stderr and call sys.exit(2).
# SystemExit is a BaseException, so demo() would NOT catch it and this whole
# lesson would stop here. We catch it by hand; section 5 makes a helper for it.
try:
    parser.parse_args(["--port", "abc", "storage-01"])
except SystemExit as exc:
    print(f"  (argparse printed its usage error to stderr and raised SystemExit({exc.code}))")

# ===========================================================================
# 2. types, choices, nargs, counting
# ===========================================================================
section("2. types, choices, nargs, counting")

p2 = argparse.ArgumentParser(prog="sensor")
p2.add_argument("readings", nargs="+", type=float, help="one or more readings")    # 1..n values
p2.add_argument("--unit", choices=["C", "F"], default="C")
p2.add_argument("--round", dest="digits", type=int, default=1)    # dest renames the attribute
p2.add_argument("-v", action="count", default=0, help="-v, -vv, -vvv")
p2.add_argument("--tag", action="append", default=[], help="repeatable")
demo("vars(p2.parse_args(['21.5', '22', '--unit', 'F', '-vv', '--tag', 'a', '--tag', 'b']))")
demo("p2.parse_args(['21.5']).digits")
note("Common actions: store (default), store_true/store_false, count, append,",
     "'extend', and BooleanOptionalAction which gives you --flag / --no-flag.")

# ===========================================================================
# 3. --help is generated for you
# ===========================================================================
section("3. --help is generated for you")

print(parser.format_help())             # what the user sees with -h / --help
demo("parser.format_usage().strip()")

# ===========================================================================
# 4. Subcommands (git-style)
# ===========================================================================
section("4. Subcommands (git-style)")

p3 = argparse.ArgumentParser(prog="svc")
sub = p3.add_subparsers(dest="command", required=True)     # args.command tells you which one ran

start = sub.add_parser("start", help="start a service")
start.add_argument("name")
start.set_defaults(func=lambda a: f"starting {a.name}")    # attach a handler per subcommand

stop = sub.add_parser("stop", help="stop a service")
stop.add_argument("name")
stop.add_argument("--force", action="store_true")
stop.set_defaults(func=lambda a: f"stopping {a.name}" + (" (forced)" if a.force else ""))

a = p3.parse_args(["stop", "immich", "--force"])
demo("a.command")
demo("a.func(a)")                       # dispatch without an if/elif chain
demo("p3.parse_args(['start', 'gitea']).func(p3.parse_args(['start', 'gitea']))")

# ===========================================================================
# 5. Errors and exit codes
# ===========================================================================
section("5. Errors and exit codes")

# Bad input -> parser.error() -> prints usage to stderr -> sys.exit(2).
# Convention: 0 = success, 1 = generic failure, 2 = usage error, 130 = Ctrl-C.
# To test error paths, catch SystemExit and silence stderr:
def try_parse(p, argv):
    buf = io.StringIO()
    with contextlib.redirect_stderr(buf):
        try:
            p.parse_args(argv)
            return 0
        except SystemExit as exc:
            return exc.code

demo("try_parse(parser, ['storage-01'])")
demo("try_parse(parser, [])")           # missing positional
demo("try_parse(parser, ['storage-01', '--bogus'])")
demo("try_parse(parser, ['storage-01', '--port', 'abc'])")
demo("try_parse(p2, ['1', '--unit', 'K'])")      # bad choice

# Since 3.9 you can ask for an exception instead of an exit — but note it
# does NOT cover every error path (missing required args still exit).
p4 = argparse.ArgumentParser(prog="x", exit_on_error=False)
p4.add_argument("--n", type=int)
demo("p4.parse_args(['--n', 'zz'])")    # argparse.ArgumentError -> caught by demo
note("Your main() should `return` an int and the script should end with",
     "sys.exit(main()). Then shells and cron can tell success from failure.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_build_parser() -> argparse.ArgumentParser:
    """
    Return a parser with: positional 'host'; '--port' int default 22;
    '--verbose' store_true.
    vars(ex_build_parser().parse_args(['storage-01'])) -> {'host': 'storage-01', 'port': 22, 'verbose': False}
    """
    todo()


def ex_parse_ping(argv: list) -> dict:
    """
    Parse ['host', '--count', N] into {'host': str, 'count': int}; count
    defaults to 4 and options may come before or after the positional.
    ex_parse_ping(['--count', '2', 'storage-01']) -> {'host': 'storage-01', 'count': 2}
    """
    todo()


def ex_dispatch(argv: list) -> str:
    """
    Subcommands: 'start NAME' -> 'starting NAME'; 'stop NAME [--force]' ->
    'stopping NAME' or 'stopping NAME (forced)'. Use add_subparsers and
    set_defaults(func=...) rather than if/elif on the command string.
    ex_dispatch(['stop', 'immich', '--force']) -> 'stopping immich (forced)'
    """
    todo()


def ex_exit_code(argv: list) -> int:
    """
    Using ex_build_parser(), return 0 when argv parses, else the exit code
    argparse would have used (2). Nothing may be printed to stderr (hint:
    contextlib.redirect_stderr into an io.StringIO).
    ex_exit_code(['storage-01']) -> 0; ex_exit_code([]) -> 2; ex_exit_code(['storage-01', '--nope']) -> 2
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("build_parser defaults", lambda: vars(ex_build_parser().parse_args(["storage-01"])),
      {"host": "storage-01", "port": 22, "verbose": False})
check("build_parser options", lambda: vars(ex_build_parser().parse_args(["storage-01", "--port", "2222", "--verbose"])),
      {"host": "storage-01", "port": 2222, "verbose": True})
check("parse_ping default", ex_parse_ping, {"host": "storage-01", "count": 4}, ["storage-01"])
check("parse_ping option first", ex_parse_ping, {"host": "storage-01", "count": 2}, ["--count", "2", "storage-01"])
check("dispatch start", ex_dispatch, "starting gitea", ["start", "gitea"])
check("dispatch stop", ex_dispatch, "stopping immich", ["stop", "immich"])
check("dispatch stop forced", ex_dispatch, "stopping immich (forced)", ["stop", "immich", "--force"])
check("exit_code ok", ex_exit_code, 0, ["storage-01"])
check("exit_code missing positional", ex_exit_code, 2, [])
check("exit_code unknown option", ex_exit_code, 2, ["storage-01", "--nope"])
_err = io.StringIO()
with contextlib.redirect_stderr(_err):
    check("exit_code is quiet", lambda: (ex_exit_code([]), _err.getvalue())[1], "")

summary()
