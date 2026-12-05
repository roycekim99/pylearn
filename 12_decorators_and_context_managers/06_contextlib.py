"""
contextlib: context managers with less boilerplate

Writing a class with __enter__/__exit__ for every two-line setup/teardown
gets old. contextlib gives you @contextmanager (a generator becomes a
context manager), ExitStack (manage a variable number of them), and small
ready-made ones: closing, suppress, redirect_stdout, nullcontext. You should
have done lesson 05 and know generators (Chapter 10).
"""

import io
import os
import tempfile
from contextlib import (contextmanager, ExitStack, closing, suppress,
                        redirect_stdout, nullcontext)

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. @contextmanager: a generator with exactly one yield
# ===========================================================================
section("1. @contextmanager: a generator with exactly one yield")

# Code before `yield` is __enter__. The yielded value is what `as` binds.
# Code after `yield` is __exit__. The generator is driven by contextlib.
@contextmanager
def banner(title):
    print(f"    --- {title} ---")
    yield title.upper()
    print(f"    --- end {title} ---")

with banner("backup") as label:
    print(f"    working on {label}")

demo("type(banner('x')).__name__")           # a _GeneratorContextManager

# ===========================================================================
# 2. try/finally, or your cleanup won't run on errors
# ===========================================================================
section("2. try/finally, or your cleanup won't run on errors")

# If the block raises, the exception is thrown INTO the generator at the
# yield. Without try/finally the lines after yield are skipped.
@contextmanager
def leaky(log):
    log.append("setup")
    yield
    log.append("cleanup")                  # skipped when the block raises!

@contextmanager
def tidy(log):
    log.append("setup")
    try:
        yield
    finally:
        log.append("cleanup")

def run(cm_factory):
    log = []
    try:
        with cm_factory(log):
            raise ValueError("boom")
    except ValueError:
        pass
    return log

demo("run(leaky)")
demo("run(tidy)")

# To SWALLOW an exception, catch it around the yield (same as returning True
# from __exit__). You can also inspect it there.
@contextmanager
def ignore(*kinds):
    try:
        yield
    except kinds as exc:
        print(f"    ignored {type(exc).__name__}: {exc}")

with ignore(ZeroDivisionError):
    1 / 0
print("    still running")

# ===========================================================================
# 3. ExitStack: a dynamic number of context managers
# ===========================================================================
section("3. ExitStack: a dynamic number of context managers")

# You can't write `with a, b, c:` when you don't know how many files there
# are. ExitStack collects them and exits all, in reverse order, even on error.
with tempfile.TemporaryDirectory() as tmp:
    paths = [os.path.join(tmp, f"{h}.log") for h in ("storage-01", "gateway-01", "app-01")]
    for p in paths:
        with open(p, "w") as f:
            f.write(f"{os.path.basename(p)} ok\n")

    with ExitStack() as stack:
        files = [stack.enter_context(open(p)) for p in paths]
        demo("[f.readline().strip() for f in files]")
        # Arbitrary cleanup functions can be registered too:
        stack.callback(print, "    callback ran last")
    demo("[f.closed for f in files]")        # all closed by the stack

# pop_all() hands the pending cleanups to a NEW stack, so you can set
# things up in one function and clean up later (the "commit" pattern).
with ExitStack() as outer:
    outer.callback(print, "    deferred cleanup")
    later = outer.pop_all()
    print("    leaving the first with-block: nothing printed yet")
later.close()

# ===========================================================================
# 4. Ready-made helpers
# ===========================================================================
section("4. Ready-made helpers")

# closing(obj): calls obj.close() on exit, for things that lack __exit__.
class Legacy:
    def close(self): print("    Legacy.close() called")

with closing(Legacy()) as leg:
    pass

# suppress(*exceptions): the "ignore" above, built in. Use it narrowly.
with suppress(FileNotFoundError):
    os.remove("/definitely/not/here.txt")
print("    suppress: survived a missing file")

# redirect_stdout(target): capture print() output. Great for testing CLIs.
buffer = io.StringIO()
with redirect_stdout(buffer):
    print("captured line 1")
    print("captured line 2")
demo("buffer.getvalue()")

# nullcontext(x): a do-nothing manager. Lets you write ONE code path when a
# resource is optional.
def read_source(path=None):
    cm = open(path) if path else nullcontext(io.StringIO("stdin-ish\n"))
    with cm as fh:
        return fh.readline().strip()

demo("read_source()")
with tempfile.NamedTemporaryFile("w+", suffix=".txt", delete=False) as nf:
    nf.write("from a file\n")
demo("read_source(nf.name)")
os.remove(nf.name)

# ===========================================================================
# 5. A note on async
# ===========================================================================
section("5. A note on async")

note("`async with` uses __aenter__/__aexit__ (both coroutines), and",
     "contextlib.asynccontextmanager turns an async generator into one.",
     "Same ideas, awaited. See Chapter 16 (concurrency).",
     "Also handy: contextlib.chdir (3.11+), ContextDecorator (use a context",
     "manager as a decorator), and AbstractContextManager as a base class.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_tagged(name: str, out: list):
    """
    A @contextmanager-based factory: entering appends f"<{name}>" to out,
    exiting appends f"</{name}>" -- ALSO when the block raises (and the
    exception must still propagate).
    with ex_tagged("b", out): pass   -> out == ["<b>", "</b>"]
    """
    todo()


def ex_capture_prints(fn) -> str:
    """
    Call fn() and return everything it printed to stdout as one string.
    ex_capture_prints(lambda: print("hi")) -> "hi\\n". Prints nothing -> "".
    Hint: redirect_stdout + io.StringIO.
    """
    todo()


def ex_read_all(paths: list[str]) -> list[str]:
    """
    Open ALL the files at once with an ExitStack, read each file's full
    contents, and return them as a list in the same order. All files must
    be closed afterwards. Empty list -> [].
    """
    todo()


def ex_quiet_int(text: str):
    """
    Return int(text), or None if text is not a valid integer. Use suppress
    instead of try/except. ex_quiet_int("42") -> 42; ex_quiet_int("x") -> None.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _tagged_ok():
    out = []
    with ex_tagged("b", out):
        out.append("body")
    out2 = []
    try:
        with ex_tagged("i", out2):
            raise ValueError
    except ValueError:
        pass
    return out == ["<b>", "body", "</b>"] and out2 == ["<i>", "</i>"]


def _read_all_ok():
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i in range(3):
            p = os.path.join(tmp, f"{i}.txt")
            with open(p, "w") as f:
                f.write(f"file {i}")
            paths.append(p)
        return ex_read_all(paths) == ["file 0", "file 1", "file 2"]


check("tagged wraps, even on error", _tagged_ok, True)
check("capture_prints", ex_capture_prints, "hi\n", lambda: print("hi"))
check("capture_prints silent", ex_capture_prints, "", lambda: None)
check("read_all three files", _read_all_ok, True)
check("read_all empty", ex_read_all, [], [])
check("quiet_int ok", ex_quiet_int, 42, "42")
check("quiet_int bad", ex_quiet_int, None, "x")

summary()
