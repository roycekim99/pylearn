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
    need("httpx")             import an optional package, or say how to get it
    skip("name", "why")       say that a check could not run here

For the interview problems in */problems/:

    run_problem(tests, fn)    run or register a problem's tests
    check_fast(...)           check() with a time limit
    drive(cls, args, calls)   run a list of method calls against a class
    build_list / build_tree   turn plain lists into linked lists and trees
"""

from __future__ import annotations

import ast
import importlib
import os
import signal
import sys
import threading
import time
import traceback
from collections import deque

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
_SKIP_CALLS = {"demo", "note", "section", "check", "summary", "exercises_block", "skip", "print"}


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
        import builtins
        import functools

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


# --------------------------------------------------------------- optional ---
# Only the chapters from 38 on use these. Everything before them needs no pip.

def need(module: str, pip_name: str | None = None):
    """Import an optional package, or print how to install it and return None."""
    _echo.flush(sys._getframe(1))
    try:
        return importlib.import_module(module)
    except ImportError:
        print(f"  [SKIP] {module} is not installed. To add it: "
              f"python3 -m pip install {pip_name or module}")
        return None


def skip(name: str, why: str) -> None:
    """Report a check that cannot run here. It does not count in the score."""
    print(f"  [SKIP] {name}: {why}")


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
        ok = expected(got) if callable(expected) and not isinstance(expected, type) else got == expected
    except Todo:
        _results.append((name, "TODO"))
        print(f"  [TODO] {name}")
        return
    except Exception:
        _results.append((name, "ERROR"))
        print(f"  [ERR ] {name}")
        traceback.print_exc(limit=1)
        return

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
    _name_chapter_problems(sys._getframe(1).f_globals.get("__file__"))


def _name_chapter_problems(lesson: str | None) -> None:
    """If the lesson's chapter has a problems/ folder, say which problems are in it."""
    if not lesson:
        return
    chapter = os.path.dirname(os.path.abspath(lesson))
    folder = os.path.join(chapter, "problems")
    if not os.path.isdir(folder):
        return
    number = os.path.basename(chapter)[:2]
    names = sorted(f[:-3] for f in os.listdir(folder) if f.endswith(".py"))
    print(f"  This chapter also has {len(names)} interview problems:")
    for start in range(0, len(names), 3):
        print("      " + ", ".join(names[start:start + 3]))
    print(f"  Solve them in {os.path.basename(chapter)}/problems/, "
          f"then: python3 learn.py test {number} <name>")


# -------------------------------------------------------------- problems ---
#
# A problem file defines tests(solve), which calls check() on whatever solution
# it is handed, and ends with run_problem(tests, your_function). Passing the
# solution in as an argument lets the runner test the worked solution with the
# same cases as yours.

_problem: tuple | None = None


def run_problem(tests, solve) -> None:
    """Run the tests when the file is executed; otherwise just register them."""
    global _problem
    _problem = (tests, solve)
    if sys._getframe(1).f_globals.get("__name__") == "__main__":
        _results.clear()
        tests(solve)
        summary()


class TooSlow(BaseException):
    """BaseException so a bare `except Exception` in a solution cannot swallow it."""


def _on_alarm(signum, frame):
    raise TooSlow


def check_fast(name: str, fn, expected, *args, limit: float = 1.0) -> None:
    """check() with a time limit, for inputs where a brute-force answer is too slow."""
    alarm = hasattr(signal, "SIGALRM") and threading.current_thread() is threading.main_thread()
    started = time.perf_counter()
    before = len(_results)
    if alarm:
        previous = signal.signal(signal.SIGALRM, _on_alarm)
        signal.setitimer(signal.ITIMER_REAL, limit)
    try:
        check(name, fn, expected, *args)
        slow = time.perf_counter() - started > limit
    except TooSlow:
        slow = True
        del _results[before:]           # the alarm may land after check() recorded a result
        _results.append((name, "FAIL"))
    finally:
        if alarm:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, previous)
    if slow:
        _results[-1] = (name, "FAIL")
        print(f"  [FAIL] {name}")
        print(f"         too slow: took more than {limit}s. A brute-force answer does not "
              f"pass this one, so look for a faster idea.")


def drive(cls, init_args: tuple, calls: list) -> list:
    """
    Build cls(*init_args), run each (method_name, *args) call in order and return
    the list of results. Used to test problems that ask you to design a class.
    """
    obj = cls(*init_args)
    return [getattr(obj, method)(*args) for method, *args in calls]


# ------------------------------------------------- linked lists and trees ---

class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class GraphNode:
    def __init__(self, val=0, neighbors=None):
        self.val, self.neighbors = val, neighbors if neighbors is not None else []


class RandomNode:
    def __init__(self, val=0, next=None, random=None):
        self.val, self.next, self.random = val, next, random


def build_list(values: list, cycle_at: int = -1) -> ListNode | None:
    """[1, 2, 3] -> 1 -> 2 -> 3. cycle_at=0 links the tail back to the head."""
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and cycle_at >= 0:
        nodes[-1].next = nodes[cycle_at]
    return nodes[0] if nodes else None


def list_to_py(head: ListNode | None, limit: int = 100_000) -> list:
    """Linked list back to a Python list. Stops at limit so a cycle cannot hang it."""
    out = []
    while head is not None and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


def build_tree(values: list) -> TreeNode | None:
    """Level order with None for a missing child: [1, 2, 3, None, 4]."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    parents = deque([root])
    i = 1
    while parents and i < len(values):
        parent = parents.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(parent, side, child)
                parents.append(child)
            i += 1
    return root


def tree_to_list(root: TreeNode | None) -> list:
    """The reverse of build_tree, with trailing Nones removed."""
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        out.append(None if node is None else node.val)
        if node is not None:
            queue.extend((node.left, node.right))
    while out and out[-1] is None:
        out.pop()
    return out


def find_node(root: TreeNode | None, val) -> TreeNode | None:
    """The first node holding val (any tree, not only search trees)."""
    if root is None or root.val == val:
        return root
    return find_node(root.left, val) or find_node(root.right, val)
