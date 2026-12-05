"""
toolkit.py — tiny helpers used by every lesson in pylearn.

You do NOT need to understand this file on day one. Come back to it after
Chapter 17 (metaprogramming) and everything here will make sense.

What it gives lessons:

    section("title")          print a big banner so output is easy to scan
    note("text")              print an indented explanation line
    demo("expr")              evaluate a Python expression *in the caller's
                              scope* and print  expr  ->  result
    todo()                    raise Todo — marks an exercise you haven't done
    check(name, fn, expected) run one exercise and report PASS / FAIL / TODO
    summary()                 print a scoreboard for this lesson's exercises
"""

from __future__ import annotations

import ast
import os
import sys
import traceback

if sys.version_info < (3, 12):
    sys.exit(f"pylearn lessons need Python 3.12+ but this is "
             f"{'.'.join(map(str, sys.version_info[:3]))} ({sys.executable}).\n"
             f"Run lessons through the runner (`python3.13 learn.py ...`) or with "
             f"`PYTHONPATH=. python3.13 <lesson>.py`.")

# ------------------------------------------------------------ source echo ---
#
# Output like  `a  ->  [1, 2, 3, 4]`  is only half the story: WHICH statement
# changed `a`? So the toolkit echoes the lesson's own top-level statements into
# the output, right before the demo()/note()/section() that follows them:
#
#     > b.append(4)
#     a                                  -> [1, 2, 3, 4]
#
# How: at import we parse the lesson file with `ast` (no execution). Every time
# a helper is called from module level we print the top-level statements that
# sit between the previous helper call and this one. Calls to the helpers
# themselves and to print() are not echoed (their output speaks for itself).
# Set PYLEARN_ECHO=0 to turn this off. Explained properly in Chapter 17.

_ECHO_ON = os.environ.get("PYLEARN_ECHO", "1") != "0"
_SKIP_CALLS = {"demo", "note", "section", "check", "summary", "exercises_block", "print"}


class _Echo:
    def __init__(self) -> None:
        self.stmts: list = []
        self.src = ""
        self.cursor = 0            # last lesson line we have echoed up to
        self.shown_headers: set = set()
        self.active = False
        main = sys.modules.get("__main__")
        path = getattr(main, "__file__", None)
        if not (_ECHO_ON and path):
            return
        try:
            self.src = open(path, encoding="utf-8").read()
            tree = ast.parse(self.src)
        except Exception:
            return
        self.module_globals = main.__dict__
        self.path = path
        self.stmts = [n for n in tree.body if not self._is_noise(n)]
        self.active = True
        # print() output must also come AFTER the statement that produced it,
        # so give the lesson module a print that flushes pending echo first.
        # Only the lesson's own namespace sees this; builtins are untouched.
        import builtins, functools

        @functools.wraps(builtins.print)
        def _print(*args, **kwargs):
            self.flush(sys._getframe(1))
            builtins.print(*args, **kwargs)

        main.__dict__.setdefault("print", _print)

    @staticmethod
    def _is_noise(node) -> bool:
        if isinstance(node, ast.ImportFrom) and node.module == "toolkit":
            return True
        if isinstance(node, ast.Expr):
            v = node.value
            if isinstance(v, ast.Constant) and isinstance(v.value, str):
                return True                      # module docstring
            if isinstance(v, ast.Call) and isinstance(v.func, ast.Name) \
                    and v.func.id in _SKIP_CALLS:
                return True
        return False

    def _text(self, node, header_only: bool = False) -> str:
        seg = ast.get_source_segment(self.src, node) or ""
        lines = seg.splitlines()
        if header_only or len(lines) > 6:
            return lines[0] + ("" if len(lines) == 1 else "\n    ...")
        return "\n".join(lines)

    def flush(self, frame) -> None:
        """Print statements executed since the last helper call (module level only)."""
        if not self.active or frame.f_code.co_name != "<module>" \
                or frame.f_globals is not self.module_globals \
                or frame.f_code.co_filename != self.path:
            return
        here = frame.f_lineno
        for node in self.stmts:
            if node.lineno <= self.cursor:
                continue
            if node.end_lineno < here:
                self._print(self._text(node))
            elif node.lineno < here <= node.end_lineno:
                # a compound statement (for/if/with/def) that CONTAINS this call:
                # show it once (short ones in full) so you know you're inside it
                if node.lineno not in self.shown_headers:
                    self.shown_headers.add(node.lineno)
                    self._print(self._text(node))
            else:
                break
        self.cursor = max(self.cursor, here)

    @staticmethod
    def _print(text: str) -> None:
        first, *rest = text.splitlines()
        print(f"  > {first}")
        for line in rest:
            print(f"    {line}")


_echo = _Echo()


# ---------------------------------------------------------------- output ---

WIDTH = 66


def section(title: str) -> None:
    """Print a banner. Lessons call this to separate ideas."""
    _echo.flush(sys._getframe(1))
    print()
    print("=" * WIDTH)
    print(f"  {title}")
    print("=" * WIDTH)


def note(*lines: str) -> None:
    """Print explanatory prose, indented so it stands apart from results."""
    _echo.flush(sys._getframe(1))
    for line in lines:
        print(f"    | {line}")


def demo(expr: str) -> object:
    """
    Evaluate `expr` in the *caller's* namespace and print it.

        x = [1, 2, 3]
        demo("x[::-1]")        # prints:  x[::-1]  ->  [3, 2, 1]

    How: sys._getframe(1) is the frame of whoever called demo(). We borrow its
    globals and locals so the expression sees the lesson's variables. This is a
    hack (the leading underscore says "not public API") but it is a famous one.
    """
    frame = sys._getframe(1)
    _echo.flush(frame)
    try:
        try:
            code = compile(expr, "<demo>", "eval")
        except SyntaxError:
            # Not an expression (e.g. `s[0] = 'J'`)? Run it as a statement.
            # Note: inside a function, exec() can't rebind the caller's locals,
            # so keep statement demos to mutations, not assignments to names.
            exec(compile(expr, "<demo>", "exec"), frame.f_globals, frame.f_locals)
            print(f"  {expr:<34} -> (statement ran)")
            return None
        value = eval(code, frame.f_globals, frame.f_locals)
        print(f"  {expr:<34} -> {value!r}")
        return value
    except Exception as exc:  # show the error instead of crashing the lesson
        print(f"  {expr:<34} -> raises {type(exc).__name__}: {exc}")
        return None


# ------------------------------------------------------------- exercises ---

class Todo(Exception):
    """Raised by todo() to mean: the learner hasn't written this yet."""


def todo() -> None:
    """Put `todo()` as the body of an exercise until you solve it."""
    raise Todo("not implemented yet — your turn!")


_results: list[tuple[str, str]] = []


def check(name: str, fn, expected, *args, **kwargs) -> None:
    """
    Run `fn(*args, **kwargs)` and compare the result with `expected`.

    If `expected` is a callable (like a lambda) it is treated as a predicate:
    the check passes when expected(result) is truthy. Handy when the exact
    value varies (randomness, time, floats).
    """
    try:
        got = fn(*args, **kwargs)
    except Todo:
        _results.append((name, "TODO"))
        print(f"  [TODO] {name}")
        return
    except Exception:
        _results.append((name, "ERROR"))
        print(f"  [ERR ] {name}")
        traceback.print_exc(limit=1)
        return

    ok = expected(got) if callable(expected) and not isinstance(expected, type) else got == expected
    if ok:
        _results.append((name, "PASS"))
        print(f"  [PASS] {name}")
    else:
        _results.append((name, "FAIL"))
        print(f"  [FAIL] {name}")
        print(f"         expected: {expected!r}")
        print(f"         got:      {got!r}")


def summary() -> int:
    """Print the scoreboard. Returns number of exercises not yet passing."""
    if not _results:
        return 0
    passed = sum(1 for _, s in _results if s == "PASS")
    total = len(_results)
    print("-" * WIDTH)
    print(f"  exercises: {passed}/{total} passing")
    if passed == total:
        print("  all done — move on to the next lesson!")
    print("-" * WIDTH)
    return total - passed


def exercises_block() -> None:
    """Banner that precedes the exercise area of a lesson."""
    _echo.flush(sys._getframe(1))
    _echo.active = False           # don't echo the exercise defs / check() lines
    section("EXERCISES  (edit this file: replace todo() with your code)")
