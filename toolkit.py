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

import sys
import traceback

# ---------------------------------------------------------------- output ---

WIDTH = 66


def section(title: str) -> None:
    """Print a banner. Lessons call this to separate ideas."""
    print()
    print("=" * WIDTH)
    print(f"  {title}")
    print("=" * WIDTH)


def note(*lines: str) -> None:
    """Print explanatory prose, indented so it stands apart from results."""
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
    section("EXERCISES  (edit this file: replace todo() with your code)")
