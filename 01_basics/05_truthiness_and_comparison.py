"""
Truthiness, comparison, and the logic operators

Every `if` in Python asks one question: is this object truthy? This lesson
teaches you to predict the answer for any object, the difference between
== and is, chained comparisons, and the fact that `and`/`or` return their
operands rather than True/False — which powers several common idioms.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Truthy and falsy
# ===========================================================================
section("1. Truthy and falsy")

# bool(x) is what `if x:` really evaluates. The falsy values are few:
demo("bool(0), bool(0.0), bool('')")
demo("bool([]), bool({}), bool(set()), bool(())")
demo("bool(None), bool(False)")
# Everything else is truthy — including strings like 'False' and lists like [0]:
demo("bool('False'), bool([0]), bool(-1), bool(' ')")
note("Falsy: None, False, zero of any numeric type, and EMPTY containers/strings.",
     "Everything else is truthy. User classes can define __bool__ or __len__.")

hosts = []
if not hosts:                          # idiomatic emptiness check, not len(hosts) == 0
    print("  no hosts configured")

# ===========================================================================
# 2. Comparison operators
# ===========================================================================
section("2. Comparison operators")

demo("3 < 5, 3 <= 3, 3 == 3.0, 3 != '3'")
demo("'apple' < 'banana'")            # strings compare lexicographically (by code point)
demo("'Zebra' < 'apple'")             # uppercase letters sort before lowercase!
demo("[1, 2, 3] < [1, 2, 4]")         # sequences compare element by element
demo("(1, 'b') < (1, 'c')")
demo("3 < 'x'")                       # different types: TypeError (Python 3 refuses to guess)

# Chained comparisons read like maths and evaluate each operand once:
temp = 42
demo("0 <= temp < 100")               # same as (0 <= temp) and (temp < 100)
demo("1 < 2 < 3 > 2")                 # legal, if odd

# ===========================================================================
# 3. == versus is
# ===========================================================================
section("3. == versus is")

# == asks "equal VALUE?" (calls __eq__). `is` asks "same OBJECT?" (identity).
a = [1, 2, 3]
b = [1, 2, 3]
demo("a == b")
demo("a is b")
demo("a is a")
# Use `is` only for singletons: None, True, False, Ellipsis, sentinels.
nothing = None
demo("nothing is None")               # the correct way
demo("nothing == None")               # works, but PEP 8 says use `is`
# The trap: CPython caches small ints and short strings, so `is` *seems* to
# work for them... until it doesn't.
x = 256; y = 256
demo("x is y")                        # True (cached small int)
x = 1000; y = 10 ** 3
demo("x == y")
note("`x is y` for larger ints is implementation-defined. Never rely on it;",
     "Python even emits a SyntaxWarning if you write `x is 1000` literally.")

# ===========================================================================
# 4. and / or / not return OPERANDS, and short-circuit
# ===========================================================================
section("4. and / or / not return OPERANDS, and short-circuit")

# `a or b`  -> a if a is truthy, else b.   (stops as soon as the answer is known)
# `a and b` -> a if a is falsy,  else b.
demo("0 or 'fallback'")
demo("'' or None or 'last'")
demo("3 or 'never evaluated'")
demo("3 and 'second'")
demo("0 and 'never'")
demo("not 0, not 'x'")                # not ALWAYS returns a real bool

# Short-circuit matters when the right side is expensive or would crash:
items = []
demo("items and items[0]")            # safe: items is falsy so items[0] never runs
demo("len(items) > 0 and items[0]")

# Common idioms built on this:
config_name = ""
name = config_name or "default"       # default value idiom
demo("name")
note("Careful: `x or default` also replaces 0, '', [] — maybe you wanted",
     "`x if x is not None else default`. Choose on purpose.")

# ===========================================================================
# 5. Conditional expression (ternary)
# ===========================================================================
section("5. Conditional expression (ternary)")

uptime = 99.95
label = "healthy" if uptime > 99.9 else "degraded"
demo("label")
demo("'even' if 7 % 2 == 0 else 'odd'")

# ===========================================================================
# 6. Comparing floats and None
# ===========================================================================
section("6. Comparing floats and None")

demo("0.1 + 0.2 == 0.3")
import math
demo("math.isclose(0.1 + 0.2, 0.3)")
demo("None == 0, None == '', None == False")   # None equals only None
demo("None < 1")                                # ordering None: TypeError

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_truthy_count(values: list) -> int:
    """Return how many items in values are truthy. ex_truthy_count([0, 1, '', 'a', None, []]) -> 2"""
    todo()


def ex_first_truthy(values: list, default=None):
    """
    Return the first truthy item, or default if none. Any mechanism is fine
    (a loop, or next() over a generator); the point is deciding truthiness.
    ex_first_truthy([0, '', 'x', 'y']) -> 'x'     ex_first_truthy([0, None], 'd') -> 'd'
    """
    todo()


def ex_in_range(value, low, high) -> bool:
    """True if low <= value <= high. Use a chained comparison. ex_in_range(5, 1, 10) -> True"""
    todo()


def ex_coalesce(value, default):
    """
    Return value unless it is None, in which case return default. Unlike
    `value or default`, falsy values like 0 and '' must be kept:
    ex_coalesce(0, 9) -> 0      ex_coalesce(None, 9) -> 9
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("truthy_count", ex_truthy_count, 2, [0, 1, "", "a", None, []])
check("truthy_count all falsy", ex_truthy_count, 0, [0, "", None])
check("first_truthy", ex_first_truthy, "x", [0, "", "x", "y"])
check("first_truthy default", ex_first_truthy, "d", [0, None], "d")
check("in_range inside", ex_in_range, True, 5, 1, 10)
check("in_range edge", ex_in_range, True, 10, 1, 10)
check("in_range outside", ex_in_range, False, 11, 1, 10)
check("coalesce keeps 0", ex_coalesce, 0, 0, 9)
check("coalesce replaces None", ex_coalesce, 9, None, 9)

summary()
