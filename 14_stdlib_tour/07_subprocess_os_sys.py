"""
subprocess, os, sys, shutil, platform: talking to the OS

Python is a great glue language because it can run other programs and ask
the OS about itself. This lesson covers subprocess.run (and its traps),
environment variables, the current directory, interpreter facts in sys,
finding executables with shutil.which, and the platform module. You should
know lists, exceptions and `with`.
Why it matters: backup scripts, deploy tools and monitors all shell out at
some point, and `shell=True` with user input is how they get hacked.
"""

import os
import platform
import shutil
import subprocess
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. subprocess.run with a LIST of arguments
# ===========================================================================
section("1. subprocess.run with a LIST of arguments")

# We run a child *Python* so this lesson works on every OS. sys.executable is
# the path of the interpreter running right now.
PY = sys.executable
result = subprocess.run([PY, "-c", "print('hello from the child')"],
                        capture_output=True, text=True)   # text=True -> str, not bytes
demo("result.returncode")
demo("result.stdout")
demo("result.stderr")
demo("type(result)")
# Without capture_output the child writes straight to YOUR terminal:
subprocess.run([PY, "-c", "print('  (this line came from a child process)')"])
# Feed stdin with input=:
demo("subprocess.run([PY, '-c', 'print(input().upper())'], input='storage-01', capture_output=True, text=True).stdout")

# ===========================================================================
# 2. Exit codes, check=, timeout=
# ===========================================================================
section("2. Exit codes, check=, timeout=")

failing = subprocess.run([PY, "-c", "import sys; sys.exit(3)"])
demo("failing.returncode")              # non-zero means failure — but run() does NOT raise...
demo("subprocess.run([PY, '-c', 'import sys; sys.exit(3)'], check=True)")     # ...unless check=True
demo("subprocess.run([PY, '-c', 'import time; time.sleep(5)'], timeout=0.3)")  # TimeoutExpired
note("Always pass check=True unless you inspect returncode yourself.",
     "Always pass a timeout for anything that talks to a network or a disk.")

# ===========================================================================
# 3. shell=True is a loaded gun
# ===========================================================================
section("3. shell=True is a loaded gun")

# With a list, each element is ONE argument, no matter what characters it has.
# With shell=True the string goes through /bin/sh, so metacharacters run.
filename = "report.txt; echo INJECTED"
demo("subprocess.run(['echo', filename], capture_output=True, text=True).stdout")
demo("subprocess.run('echo ' + filename, shell=True, capture_output=True, text=True).stdout")
note("The second call executed the attacker's 'echo INJECTED'. With rm -rf",
     "instead of echo you'd be restoring from backup. Use lists; if you truly",
     "need the shell, quote with shlex.quote() and never trust the input.")
import shlex
demo("shlex.split('ssh -p 2222 admin@storage-01 \"ls -la\"')")   # the reverse: string -> safe list

# ===========================================================================
# 4. os: environment and directories
# ===========================================================================
section("4. os: environment and directories")

demo("os.environ.get('HOME') is not None")
demo("os.environ.get('PYLEARN_DEMO', 'unset')")
# Children inherit the environment. Pass a modified COPY, don't mutate os.environ.
child_env = {**os.environ, "PYLEARN_DEMO": "app-01"}
demo("subprocess.run([PY, '-c', 'import os; print(os.environ[\"PYLEARN_DEMO\"])'], env=child_env, capture_output=True, text=True).stdout.strip()")
demo("'PYLEARN_DEMO' in os.environ")    # the parent is untouched
demo("os.getcwd() == os.path.abspath('.')")
demo("os.getpid() > 0")
demo("os.cpu_count()")
demo("os.name")                         # 'posix' or 'nt' — coarse; prefer sys.platform
demo("os.sep, os.pathsep, os.linesep")
note("For paths use pathlib (Chapter 06). os.path is the older function-based API.")

# ===========================================================================
# 5. sys: facts about this interpreter
# ===========================================================================
section("5. sys: facts about this interpreter")

demo("sys.platform")                    # 'darwin', 'linux', 'win32'
demo("sys.version_info[:3]")
demo("sys.version_info >= (3, 12)")     # tuple comparison: the right way to version-check
demo("sys.executable")
demo("sys.argv")                        # argv[0] is the script path
demo("sys.path[0]")                     # where imports are searched first: the script's folder
demo("sys.getrecursionlimit()")
demo("sys.maxsize > 2**32")             # 64-bit build?
demo("sys.stdout.isatty()")             # False when piped/redirected
note("sys.exit(n) raises SystemExit(n); it's how a script sets its exit code.")

# ===========================================================================
# 6. shutil.which and platform
# ===========================================================================
section("6. shutil.which and platform")

demo("shutil.which('python3') is not None")
demo("shutil.which('definitely-not-a-command-xyz')")     # None: not on PATH
demo("shutil.which(PY) == PY or shutil.which(PY) is not None")
demo("platform.system()")               # 'Darwin', 'Linux', 'Windows'
demo("platform.machine()")              # 'arm64', 'x86_64'
demo("platform.python_version()")
demo("platform.python_implementation()")
note("shutil also has copy/copytree/rmtree/move/disk_usage/get_terminal_size.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_python_says(text: str) -> str:
    """
    Run a CHILD python (sys.executable) that prints `text`, and return the
    child's stdout without the trailing newline. Pass text as an ARGUMENT
    (sys.argv) rather than pasting it into the -c code, so quotes are safe.
    ex_python_says("hello world") -> 'hello world'
    """
    todo()


def ex_child_exit_code(code: int) -> int:
    """
    Run a child python that exits with `code` and return the code you observed.
    ex_child_exit_code(7) -> 7; ex_child_exit_code(0) -> 0
    """
    todo()


def ex_env_in_child(name: str, value: str) -> str:
    """
    Run a child python with environment variable `name` set to `value` and
    return what the child sees for it (os.environ[name], stripped). The
    PARENT's os.environ must not change.
    ex_env_in_child("PYLEARN_X", "42") -> '42'
    """
    todo()


def ex_has_command(name: str) -> bool:
    """Return True if an executable called `name` is on PATH. ex_has_command('zzz-nope') -> False"""
    todo()


def ex_version_at_least(major: int, minor: int) -> bool:
    """
    True if the running interpreter is at least major.minor. Compare tuples;
    do not compare strings. ex_version_at_least(3, 12) -> True; (4, 0) -> False
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("python_says", ex_python_says, "hello world", "hello world")
check("python_says with quotes", ex_python_says, "it's \"quoted\"", "it's \"quoted\"")
check("child_exit_code 7", ex_child_exit_code, 7, 7)
check("child_exit_code 0", ex_child_exit_code, 0, 0)
check("env_in_child", ex_env_in_child, "42", "PYLEARN_X", "42")
check("env_in_child leaves parent alone", lambda: (ex_env_in_child("PYLEARN_Y", "1"), "PYLEARN_Y" in os.environ)[1], False)
check("has_command missing", ex_has_command, False, "definitely-not-a-command-xyz")
check("has_command python", ex_has_command, lambda got: isinstance(got, bool), "python3")
check("version_at_least 3.12", ex_version_at_least, True, 3, 12)
check("version_at_least future", ex_version_at_least, False, 4, 0)
check("version_at_least next minor", ex_version_at_least, False, sys.version_info.major, sys.version_info.minor + 1)

summary()
