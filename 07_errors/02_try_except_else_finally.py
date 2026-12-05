"""
try / except / else / finally: the full form

Handling errors is a control-flow tool. This lesson covers the four-clause
form and the exact order things run, catching specific types vs bare
except, the exception object and .args, multiple except clauses and tuples
of types, what else and finally are FOR, re-raising with bare raise, and
the return-in-finally trap. You should have read lesson 01.

Why it matters: a script that catches too much hides bugs; one that catches
too little dies on the first odd input. Precision here is the whole game.
"""

import tempfile
import warnings
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The four clauses and their order
# ===========================================================================
section("1. The four clauses and their order")

def attempt(fn):
    try:
        print("    try:     running", fn.__name__)
        result = fn()
    except ZeroDivisionError as e:
        print("    except:  caught", type(e).__name__)
        result = None
    else:
        print("    else:    no exception -> result", result)
    finally:
        print("    finally: always runs")
    return result

def ok():   return 10 / 2
def boom(): return 10 / 0
attempt(ok)
print()
attempt(boom)
note("try -> (except | else) -> finally. else runs only if NOTHING was raised;",
     "finally runs no matter what — even on return, break, continue or a",
     "second exception.")

# ===========================================================================
# 2. Catch specific types. Bare except is a bug.
# ===========================================================================
section("2. Catch specific types. Bare except is a bug.")

def to_port(text):
    try:
        return int(text)
    except ValueError:                   # only the error we EXPECT
        return None

demo("to_port('8080'), to_port('eighty')")
demo("to_port(None)")                    # TypeError escapes — good! that's a programming bug
# A bare `except:` catches EVERYTHING including KeyboardInterrupt (Ctrl-C),
# SystemExit (sys.exit) and typos in your own code. You can't stop the program.
def swallow_all():
    try:
        raise KeyboardInterrupt           # user pressed Ctrl-C
    except:                               # noqa — shown as the anti-pattern
        return "ignored your Ctrl-C"
demo("swallow_all()")
note("If you need a catch-all use `except Exception:` — it excludes",
     "KeyboardInterrupt and SystemExit — and log the traceback (chapter 14, logging).")

# ===========================================================================
# 3. The exception object: as e, args, str(e)
# ===========================================================================
section("3. The exception object: as e, args, str(e)")

try:
    {"storage-01": 1}["app-01"]
except KeyError as e:
    demo("e")
    demo("e.args")                       # the constructor arguments, as a tuple
    demo("str(e)")                       # KeyError's str() is the repr of the key: note the quotes
    demo("type(e).__name__")
demo("e")                                # NameError! `e` is deleted when the block ends
note("Python unbinds `e` after the except block to break a reference cycle",
     "(the exception holds the traceback, the traceback holds the frame).",
     "Copy it to another name if you need it later: err = e.")

# ===========================================================================
# 4. Several except clauses, and tuples of types
# ===========================================================================
section("4. Several except clauses, and tuples of types")

def read_setting(cfg, key):
    try:
        return int(cfg[key])
    except KeyError:
        return "missing"
    except (ValueError, TypeError):      # one handler for several types
        return "bad value"

cfg = {"port": "8080", "retries": "three", "debug": None}
demo("read_setting(cfg, 'port')")
demo("read_setting(cfg, 'nope')")
demo("read_setting(cfg, 'retries')")
demo("read_setting(cfg, 'debug')")

# ORDER MATTERS: the first matching clause wins, and a base class matches
# all its subclasses. Put specific types first.
def shadowed():
    try:
        [][0]
    except LookupError:
        return "generic LookupError handler"
    except IndexError:                   # never reached: IndexError IS a LookupError
        return "specific IndexError handler"
demo("shadowed()")

# ===========================================================================
# 5. What else and finally are for
# ===========================================================================
section("5. What else and finally are for")

# else: keep the try body MINIMAL so you only catch errors from the risky
# line, not from the code that uses its result.
def parse_and_double(text):
    try:
        n = int(text)
    except ValueError:
        return "not a number"
    else:
        return n * 2                     # a bug HERE would not be masked by the except
demo("parse_and_double('21'), parse_and_double('x')")

# finally: cleanup that must happen whether or not it worked. `with` is
# built on exactly this (chapter 06/05, chapter 12).
tmp = Path(tempfile.mkdtemp())
def write_report(fail):
    f = open(tmp / "report.txt", "w", encoding="utf-8")
    try:
        f.write("ok\n")
        if fail:
            raise OSError("disk full (pretend)")
        return "written"
    finally:
        f.close()                        # runs on return AND on raise
        print("    finally closed the file; f.closed =", f.closed)
demo("write_report(False)")
demo("write_report(True)")
import shutil; shutil.rmtree(tmp)

# ===========================================================================
# 6. Re-raise with a bare raise
# ===========================================================================
section("6. Re-raise with a bare raise")

# Log/annotate and let it continue up the stack. `raise` alone re-raises the
# CURRENT exception with its original traceback intact.
log = []
def logged_int(text):
    try:
        return int(text)
    except ValueError:
        log.append(f"bad int: {text!r}")
        raise                            # not `raise e` — that would add a frame

demo("logged_int('8080')")
demo("logged_int('x')")                  # still a ValueError for the caller
demo("log")
note("`raise e` works but rewrites the traceback origin to this line.",
     "Bare `raise` keeps the evidence. Prefer it.")

# ===========================================================================
# 7. Traps: return in finally, exceptions inside except
# ===========================================================================
section("7. Traps: return in finally, exceptions inside except")

# A return/break/continue in finally OVERRIDES whatever the try block was
# doing — including an in-flight exception, which silently vanishes.
# Python 3.14 emits a SyntaxWarning for this (PEP 765), so this snippet is
# compiled from a string with warnings muted; in your own code just don't.
src = '''
def swallow():
    try:
        return 1 / 0
    finally:
        return "fine, apparently"
'''
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    exec(src)
demo("swallow()")                        # the ZeroDivisionError is GONE

# An exception raised inside an except block replaces the one being handled
# (the original is chained as __context__; the traceback prints both, oldest first).
def double_fault():
    try:
        1 / 0
    except ZeroDivisionError:
        return {}["cleanup_key"]          # KeyError while handling ZeroDivisionError
demo("double_fault()")

# try/except inside a loop with continue — the common 'skip bad rows' shape.
good = []
for raw in ["22", "x", "443", ""]:
    try:
        good.append(int(raw))
    except ValueError:
        continue
demo("good")


def _tmp_file(text):
    d = Path(tempfile.mkdtemp(prefix="pylearn_ex_"))
    p = d / "f.txt"
    p.write_text(text, encoding="utf-8")
    return p

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_safe_int(value, default: int) -> int:
    """
    Return int(value), or default when value cannot be converted (bad
    string OR wrong type such as None). Catch exactly the two types involved.
    ex_safe_int('42', 0) -> 42; ex_safe_int('4x2', 0) -> 0; ex_safe_int(None, -1) -> -1
    """
    todo()


def ex_divide_report(a: float, b: float) -> str:
    """
    Return 'ok: <a/b>' when the division works and 'error: <message>' when
    it raises ZeroDivisionError, where <message> is str(exc). Put the
    success formatting in an else clause.
    ex_divide_report(1, 2) -> 'ok: 0.5'; ex_divide_report(1, 0) -> 'error: division by zero'
    """
    todo()


def ex_first_line(path) -> str:
    """
    Return the first line of the file (newline stripped), or '' if the file
    does not exist. The file must be closed afterwards even if reading fails
    (use with, or try/finally). Empty file -> ''.
    """
    todo()


def ex_call_log(fn) -> list:
    """
    Call fn() and return a list of events in order: 'start', then either
    'ok' (fn returned) or 'error:<ExceptionName>' (fn raised any Exception),
    then ALWAYS 'done' as the last item — build it with try/except/else/finally.
    ex_call_log(lambda: 1) -> ['start', 'ok', 'done']
    ex_call_log(lambda: 1 / 0) -> ['start', 'error:ZeroDivisionError', 'done']
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("safe_int: ok", ex_safe_int, 42, "42", 0)
check("safe_int: bad string", ex_safe_int, 0, "4x2", 0)
check("safe_int: None", ex_safe_int, -1, None, -1)

check("divide_report: ok", ex_divide_report, "ok: 0.5", 1, 2)
check("divide_report: zero", ex_divide_report, "error: division by zero", 1, 0)

_p = _tmp_file("boot ok\nnfs mounted\n")
_empty = _tmp_file("")
check("first_line", ex_first_line, "boot ok", _p)
check("first_line: missing file", ex_first_line, "", _p.with_name("missing.txt"))
check("first_line: empty file", ex_first_line, "", _empty)
shutil.rmtree(_p.parent)
shutil.rmtree(_empty.parent)

check("call_log: ok", ex_call_log, ["start", "ok", "done"], lambda: 1)
check("call_log: error", ex_call_log, ["start", "error:ZeroDivisionError", "done"], lambda: 1 / 0)

summary()
