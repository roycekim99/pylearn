"""
Reading tracebacks: what Python is telling you

A traceback is not noise — it is a map from the crash back to your code.
This lesson dissects one, shows why you read it bottom-up, then tours the
exception types you will meet most (NameError, TypeError, ValueError,
KeyError, IndexError, AttributeError, ZeroDivisionError and friends) with
the code that triggers each. You should know functions and dicts/lists.

Why it matters: the difference between a 5-minute fix and an hour of
print-debugging is usually whether you actually read the traceback.
"""

import traceback

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Anatomy of a traceback
# ===========================================================================
section("1. Anatomy of a traceback")

# Three small functions so the traceback has depth. The crash is in the
# innermost one, but the CALL that led there starts at the top.
def load_config(path):
    return parse_config(path.read())

def parse_config(text):
    return int(text.strip())

def main_like():
    import io
    load_config(io.StringIO("port = 8080"))

try:
    main_like()
except Exception:
    tb_text = traceback.format_exc()        # the exact text Python would print
print(tb_text)

note("Read it BOTTOM-UP:",
     "  last line      -> WHAT: the exception type and message",
     "  line above it  -> WHERE: the file, line number and source that raised",
     "  going upward   -> HOW we got there: each caller, outermost at the top",
     "'most recent call last' means the deepest frame is printed last.",
     "Find the LAST frame that is in YOUR code (not site-packages or the",
     "stdlib): that is almost always where the fix goes.")
note("3.11+ adds ^^^^ markers under the exact sub-expression that failed;",
     "3.13+ colours tracebacks in a terminal. Same structure, easier to read.")

# ===========================================================================
# 2. NameError — the name does not exist here
# ===========================================================================
section("2. NameError — the name does not exist here")

demo("undefined_variable")
demo("prnt('hi')")                       # 3.10+ suggests: Did you mean: 'print'?
def scope_bug():
    total += 1                           # assignment makes `total` LOCAL, read before set
    return total
total = 0
demo("scope_bug()")                      # UnboundLocalError is a NameError subclass
note("Typo, missing import, or assignment inside a function to a name you",
     "meant as global (chapter 04 scope). The message names the culprit.")

# ===========================================================================
# 3. TypeError — right operation, wrong kind of thing
# ===========================================================================
section("3. TypeError — right operation, wrong kind of thing")

demo("'load: ' + 1.5")                   # str + float
demo("len(42)")                          # ints have no length
demo("None()")                           # calling something that isn't callable
demo("[1, 2, 3]['0']")                   # list index must be int, not str
def ping(host, count=1): return (host, count)
demo("ping()")                           # missing argument
demo("ping('storage-01', 1, 2)")                # too many
demo("ping(host='storage-01', hots=3)")         # unknown keyword (spot the typo)
note("TypeError means: the TYPES don't fit the operation. Check what each",
     "operand actually is with type(); it is often None from a function",
     "that forgot to `return`.")

# ===========================================================================
# 4. ValueError — right type, unacceptable value
# ===========================================================================
section("4. ValueError — right type, unacceptable value")

demo("int('8080 ')")                     # fine: int() strips whitespace
demo("int('80a0')")                      # not a number
demo("float('nan') == float('nan')")     # legal, just surprising (NaN != NaN)
demo("[1, 2, 3].remove(9)")              # 9 is an int, but not in the list
demo("'a,b'.split(',', 'x')")            # TypeError, not ValueError: wrong TYPE for maxsplit
a, b = 1, 2
demo("(a, b, c) = (1, 2)")               # unpacking count mismatch is a ValueError too
note("ValueError: the type is acceptable but this particular value isn't.")

# ===========================================================================
# 5. LookupError family: KeyError and IndexError
# ===========================================================================
section("5. LookupError family: KeyError and IndexError")

hosts = {"storage-01": "10.20.1.5", "gateway-01": "10.20.1.3"}
demo("hosts['app-01']")                  # KeyError shows the missing KEY (repr'd)
demo("hosts.get('app-01')")              # the safe alternative returns None
ports = [22, 80, 443]
demo("ports[3]")                         # valid indexes are 0..2
demo("ports[-4]")
demo("ports[1:99]")                      # slices never raise — they clip
demo("issubclass(KeyError, LookupError), issubclass(IndexError, LookupError)")
note("Both inherit from LookupError, so `except LookupError` catches either.")

# ===========================================================================
# 6. AttributeError — the object has no such attribute
# ===========================================================================
section("6. AttributeError — the object has no such attribute")

demo("'storage-01'.uppercase()")                # 3.12 suggests 'upper'
demo("None.strip()")
note("'NoneType' object has no attribute X is THE classic. Something returned",
     "None — re.match that failed, dict.get on a missing key, a function",
     "without return — and you used the result as if it were real.")
import re
m = re.match(r"\d+", "port 8080")        # no digits at the START -> None
demo("m.group()")

# ===========================================================================
# 7. Arithmetic and others you will meet early
# ===========================================================================
section("7. Arithmetic and others you will meet early")

demo("1 / 0")
demo("10 % 0")
demo("0 / 1")                            # fine
demo("import nonexistent_module")        # ModuleNotFoundError (demo() runs statements via exec)
demo("__import__('nonexistent_module')") # ModuleNotFoundError (subclass of ImportError)
demo("open('/definitely/not/here.txt')") # FileNotFoundError (subclass of OSError)
def recurse(n): return recurse(n + 1)
demo("recurse(0)")                       # RecursionError (default limit ~1000)
demo("assert 1 == 2, 'math is broken'")  # AssertionError, with your message attached
note("Exceptions form a tree. BaseException > Exception > (ArithmeticError,",
     "LookupError, OSError, ValueError, TypeError, ...). Lesson 02 uses this",
     "to decide what to catch. See `python3 -c 'help(\"exceptions\")'` ... or",
     "the built-in exceptions page in the docs.")
demo("ZeroDivisionError.__mro__[:3]")

# ===========================================================================
# 8. The reading checklist
# ===========================================================================
section("8. The reading checklist")

note("1. Jump to the last line: type + message. Read the message literally.",
     "2. Go one frame up: which line of YOUR code raised? Open it.",
     "3. Ask: what value did I expect there, and what was it actually?",
     "4. If a value is None/str/int when it shouldn't be, chase where it came from.",
     "5. 'During handling of the above exception, another exception occurred'",
     "   means two tracebacks: the FIRST one is usually the real cause (see lesson 02).")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_exception_name(fn) -> str:
    """
    Call fn() with no arguments. Return the NAME of the exception type it
    raises (e.g. 'ZeroDivisionError'), or 'none' if it returns normally.
    ex_exception_name(lambda: 1 / 0) -> 'ZeroDivisionError'
    Hint: type(exc).__name__ inside an except block.
    """
    todo()


def ex_classify(exc: BaseException) -> str:
    """
    Return 'lookup' if exc is a LookupError (KeyError, IndexError...),
    'arith' if it is an ArithmeticError (ZeroDivisionError, OverflowError...),
    and 'other' for anything else. Use isinstance, not name comparison.
    ex_classify(KeyError('x')) -> 'lookup'
    """
    todo()


def ex_last_line(tb_text: str) -> str:
    """
    Given the text of a traceback, return its final non-empty line (the
    'Type: message' line) with surrounding whitespace stripped.
    For the traceback printed in section 1 -> "ValueError: invalid literal
    for int() with base 10: 'port = 8080'".
    """
    todo()


def ex_culprit_lineno(tb_text: str) -> int:
    """
    Return the line number from the LAST 'File "...", line N, in ...' entry
    in a traceback text (the frame that actually raised), as an int.
    Hint: iterate lines, look for '  File "', and parse the number after
    'line ' — str methods or a regex both work.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("exception_name: ZeroDivisionError", ex_exception_name, "ZeroDivisionError", lambda: 1 / 0)
check("exception_name: KeyError", ex_exception_name, "KeyError", lambda: {}["x"])
check("exception_name: no error", ex_exception_name, "none", lambda: 42)

check("classify: KeyError", ex_classify, "lookup", KeyError("x"))
check("classify: IndexError", ex_classify, "lookup", IndexError())
check("classify: ZeroDivisionError", ex_classify, "arith", ZeroDivisionError())
check("classify: ValueError", ex_classify, "other", ValueError())

check("last_line", ex_last_line,
      "ValueError: invalid literal for int() with base 10: 'port = 8080'", tb_text)
check("last_line: trailing blank lines", ex_last_line, "KeyError: 'x'", "Traceback...\n  File x\nKeyError: 'x'\n\n")

_expected_lineno = next(int(ln.split("line ")[1].split(",")[0])
                        for ln in reversed(tb_text.splitlines()) if ln.startswith('  File "'))
check("culprit_lineno", ex_culprit_lineno, _expected_lineno, tb_text)
check("culprit_lineno: synthetic", ex_culprit_lineno, 7,
      'Traceback (most recent call last):\n  File "a.py", line 3, in <module>\n    f()\n'
      '  File "a.py", line 7, in f\n    1/0\nZeroDivisionError: division by zero\n')

summary()
