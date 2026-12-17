"""
stdin, stdout, stderr, argv and exit codes

A script is a program other programs talk to. This lesson covers sys.argv,
why errors go to sys.stderr, print()'s file= / flush= / sep= / end=, reading
sys.stdin only when it is not a terminal, input() that cannot hang,
redirect_stdout for capturing output, and exit codes via sys.exit. You
should know open() and basic functions.

Why it matters: `monitor status | grep ERROR` only works if your script
plays by the Unix rules — data on stdout, noise on stderr, non-zero on fail.
"""

import io
import os
import subprocess
import sys
from contextlib import redirect_stderr, redirect_stdout

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. sys.argv: the command line as a list of strings
# ===========================================================================
section("1. sys.argv: the command line as a list of strings")

demo("sys.argv[0].rsplit('/', 1)[-1]")     # argv[0] is the script path
demo("sys.argv[1:]")                        # the arguments — empty when run via learn.py
note("Everything in argv is a str. '--port 8080' arrives as ['--port', '8080'];",
     "you call int() yourself. argparse (chapter 14) does that for you;",
     "here is the hand-rolled shape so you understand what it automates:")

def parse(argv):
    opts = {"verbose": False, "host": None, "files": []}
    it = iter(argv)
    for arg in it:
        if arg in ("-v", "--verbose"):
            opts["verbose"] = True
        elif arg == "--host":
            opts["host"] = next(it, None)       # consume the following token
        else:
            opts["files"].append(arg)
    return opts

demo("parse(['-v', '--host', 'storage-01', 'a.log', 'b.log'])")
demo("parse([])")

# ===========================================================================
# 2. stdout is for data, stderr is for humans
# ===========================================================================
section("2. stdout is for data, stderr is for humans")

# Both are file objects. print() writes to sys.stdout unless told otherwise.
print("this is stdout — a pipe or redirect captures it")
print("this is stderr — it stays on the terminal", file=sys.stderr)
sys.stderr.flush()                              # so the two streams don't interleave oddly here
demo("sys.stdout.isatty()")                     # False under learn.py (captured) or a pipe
demo("sys.stdout.encoding")
note("Try it:  python3 06_files_and_io/06_stdin_stdout_and_args.py > /dev/null",
     "Only the stderr line survives. That is why warnings go to stderr.")

# print has four knobs you will use: sep, end, file, flush.
print("storage-01", "gateway-01", "app-01", sep=" | ", end=" <-\n")
print("progress: 50%", end="\r", flush=True)    # \r returns to line start; flush pushes it NOW
print("progress: 100%")
note("stdout is line-buffered on a terminal but BLOCK-buffered into a pipe or",
     "file. Without flush=True a crashed script can lose its last prints.",
     "`python3 -u` or PYTHONUNBUFFERED=1 disables buffering globally.")

# ===========================================================================
# 3. stdin: read it only when something is piped in
# ===========================================================================
section("3. stdin: read it only when something is piped in")

# sys.stdin is a text file object. When you run `cat hosts.txt | python3 x.py`
# it holds the file; when you run the script bare it is your keyboard, and
# reading would BLOCK waiting for you. isatty() tells the two apart.
demo("sys.stdin.isatty()")
if not sys.stdin.isatty():
    piped = sys.stdin.read()                    # safe: a pipe or /dev/null ends
    demo("len(piped)")                          # 0 under learn.py (/dev/null)
else:
    note("stdin is a terminal: skipping the read so this lesson never hangs.",
         "Try:  echo 'storage-01 gateway-01' | PYTHONPATH=. python3 06_files_and_io/06_stdin_stdout_and_args.py")
note("Idiom:  for line in sys.stdin:  — streams line by line like any file.",
     "Idiom:  sys.stdin.buffer.read()  — raw bytes instead of decoded text.")

# ===========================================================================
# 4. input() that cannot hang
# ===========================================================================
section("4. input() that cannot hang")

# input() reads one line from stdin. On /dev/null it raises EOFError at once;
# on a terminal it waits forever. Wrap both cases:
def ask(prompt: str, default: str) -> str:
    if sys.stdin.isatty() and not os.environ.get("PYLEARN_ASK"):
        return default                          # interactive run: don't block the lesson
    try:
        answer = input(prompt)
    except EOFError:                            # stdin closed or empty
        print()                                 # end the dangling prompt line
        return default
    return answer.strip() or default

demo("ask('host? ', 'storage-01')")
note("Set PYLEARN_ASK=1 when running this file by hand to actually be asked.",
     "input() returns a str; convert and validate it yourself.")

# ===========================================================================
# 5. Capturing output: redirect_stdout and StringIO
# ===========================================================================
section("5. Capturing output: redirect_stdout and StringIO")

buf = io.StringIO()                             # an in-memory text file
with redirect_stdout(buf):
    print("captured line 1")
    print("captured line 2")
demo("buf.getvalue()")
demo("buf.getvalue().count('\\n')")
err = io.StringIO()
with redirect_stderr(err):
    print("quiet warning", file=sys.stderr)
demo("err.getvalue()")
note("Tests use this to assert on what a CLI prints (chapter 15).",
     "It only redirects Python-level sys.stdout, not child processes.")

# ===========================================================================
# 6. Exit codes: how the shell knows you failed
# ===========================================================================
section("6. Exit codes: how the shell knows you failed")

# sys.exit(n) raises SystemExit; the interpreter exits with status n.
# sys.exit('message') prints the message to stderr and exits with 1.
# We demonstrate in a CHILD python so this lesson itself keeps running.
def run(code: str):
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()

demo("run('import sys; sys.exit(0)')")
demo("run('import sys; sys.exit(3)')")
demo("run('import sys; sys.exit(\"config missing\")')")   # message -> stderr, code 1
demo("run('raise ValueError(\"boom\")')[0]")              # uncaught exception -> 1
demo("run('print(\"ok\")')")                               # normal end -> 0
# Feeding stdin to a child: this is what a pipe looks like from the inside.
r = subprocess.run([sys.executable, "-c", "import sys; print(sys.stdin.isatty(), sys.stdin.read().split())"],
                   input="storage-01 gateway-01\n", capture_output=True, text=True)
demo("r.stdout.strip()")
note("Convention: 0 success, 1 generic failure, 2 bad usage (argparse uses it),",
     "64-78 are the BSD sysexits (EX_USAGE=64, EX_NOINPUT=66, EX_CONFIG=78).",
     "In a shell: `python3 x.py; echo $?` shows the code.")

# ===========================================================================
# 7. The shape of a real script
# ===========================================================================
section("7. The shape of a real script")

note("def main(argv: list[str]) -> int:",
     "    opts = parse(argv)",
     "    ...                       # data -> print(), problems -> print(file=sys.stderr)",
     "    return 0                  # or 1/2/...",
     "",
     "if __name__ == '__main__':",
     "    sys.exit(main(sys.argv[1:]))",
     "",
     "main() takes argv as a parameter so tests can call main(['--host', 'storage-01'])",
     "without touching the real command line. Chapter 08 covers __main__.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_parse_args(argv: list) -> dict:
    """
    Hand-roll a tiny parser. Return {'host': str|None, 'verbose': bool,
    'files': list}. '--host X' sets host, '-v' sets verbose True, anything
    else is a positional file (in order).
    ex_parse_args(['--host', 'storage-01', '-v', 'a.log']) -> {'host': 'storage-01', 'verbose': True, 'files': ['a.log']}
    ex_parse_args([]) -> {'host': None, 'verbose': False, 'files': []}
    """
    todo()


def ex_count_words(stream) -> int:
    """
    Count whitespace-separated words in a text stream (anything with lines,
    e.g. sys.stdin or io.StringIO), reading line by line. 'a b\\nc\\n' -> 3.
    An empty stream -> 0.
    """
    todo()


def ex_capture(fn) -> str:
    """
    Call fn() and return everything it printed to stdout as a string.
    ex_capture(lambda: print('hi')) -> 'hi\\n'. Hint: redirect_stdout + StringIO.
    """
    todo()


def ex_warn(msg: str) -> None:
    """
    Write 'warning: ' + msg + newline to STDERR (not stdout). Return None.
    The check captures sys.stderr to verify.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("parse_args", ex_parse_args, {"host": "storage-01", "verbose": True, "files": ["a.log"]},
      ["--host", "storage-01", "-v", "a.log"])
check("parse_args: empty", ex_parse_args, {"host": None, "verbose": False, "files": []}, [])
check("parse_args: files before flag", ex_parse_args,
      {"host": "pi", "verbose": False, "files": ["x", "y"]}, ["x", "--host", "pi", "y"])

check("count_words", ex_count_words, 3, io.StringIO("a b\nc\n"))
check("count_words: empty", ex_count_words, 0, io.StringIO(""))

check("capture", ex_capture, "hi\n", lambda: print("hi"))
check("capture: silent fn", ex_capture, "", lambda: None)

def _warn_check():
    out, errbuf = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(errbuf):
        ex_warn("disk at 91%")
    return (out.getvalue(), errbuf.getvalue())
check("warn goes to stderr only", _warn_check, ("", "warning: disk at 91%\n"))

summary()
