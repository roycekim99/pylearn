"""
if / elif / else: making decisions

Conditions, what Python treats as true or false, how to keep branches flat
with guard clauses, and the one-line conditional expression. You should
already know variables, numbers, strings and `==`. Nearly every bug report
you'll ever read boils down to "the condition was wrong" — learn to write
them so the intent is obvious.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. if / elif / else
# ===========================================================================
section("1. if / elif / else")

# An `if` runs its block when the condition is true. `elif` ("else if")
# chains more tests; only the FIRST true branch runs. `else` catches the rest.
# The colon and the 4-space indent are the syntax — no braces, no `then`.
cpu_temp = 71

if cpu_temp >= 85:
    print("CRITICAL: throttling")
elif cpu_temp >= 70:
    print("warm — fan speed up")
elif cpu_temp >= 50:
    print("normal")
else:
    print("idle")

# Order matters. Both tests below are true for 71, but only the first fires.
note("elif chains stop at the first match — put the most specific test first.")

# ===========================================================================
# 2. Comparisons and boolean operators
# ===========================================================================
section("2. Comparisons and boolean operators")

demo("cpu_temp > 70")
demo("cpu_temp == 71.0")          # int vs float compare by value
demo("'storage-01' != 'STORAGE-01'")            # strings are case-sensitive
demo("10 <= cpu_temp < 80")       # chained comparison: both halves must hold
demo("cpu_temp > 50 and cpu_temp < 80")
demo("cpu_temp < 50 or cpu_temp > 90")
demo("not cpu_temp > 50")

# `and`/`or` short-circuit: the right side is skipped if the left decides.
# That's why this doesn't crash even though 10 / 0 would:
divisor = 0
demo("divisor != 0 and 10 / divisor > 1")

# Classic bug: `x == 1 or 2` does NOT mean "x is 1 or 2". It means
# `(x == 1) or 2`, and 2 is always truthy, so the whole thing is always true.
host = "app-01"
demo("host == 'storage-01' or 'gateway-01'")           # -> 'gateway-01', which is truthy. Bug!
demo("host == 'storage-01' or host == 'gateway-01'")   # correct
demo("host in ('storage-01', 'gateway-01')")           # idiomatic

# ===========================================================================
# 3. Truthiness (preview)
# ===========================================================================
section("3. Truthiness (preview)")

# `if x:` doesn't need x to be True/False. Python asks bool(x). Empty things,
# zero, and None are "falsy"; everything else is "truthy".
demo("bool(0), bool(0.0), bool('')")
demo("bool([]), bool({}), bool(None)")
demo("bool('0'), bool([0]), bool(' ')")   # non-empty -> truthy, even '0'
note("Idiom: `if items:` instead of `if len(items) > 0`.",
     "Pitfall: 0 is a real value but falsy — use `if x is None` for 'missing'.")

readings = []
if not readings:
    print("no readings yet")

# ===========================================================================
# 4. Nesting vs guard clauses
# ===========================================================================
section("4. Nesting vs guard clauses")

# Nested ifs push the interesting code to the right and make you track three
# conditions at once. A *guard clause* handles the bad cases first and
# returns early, leaving the happy path flat.
def nested_can_deploy(host, online, disk_free_gb):
    if host is not None:
        if online:
            if disk_free_gb > 5:
                return f"deploying to {host}"
            else:
                return "not enough disk"
        else:
            return "host offline"
    else:
        return "no host"

def guarded_can_deploy(host, online, disk_free_gb):
    if host is None:
        return "no host"
    if not online:
        return "host offline"
    if disk_free_gb <= 5:
        return "not enough disk"
    return f"deploying to {host}"      # the happy path, un-indented

demo("nested_can_deploy('storage-01', True, 40)")
demo("guarded_can_deploy('storage-01', True, 40)")
demo("guarded_can_deploy(None, True, 40)")
note("Same behaviour. The guarded version is easier to read, extend and test.")

# ===========================================================================
# 5. The conditional expression (ternary)
# ===========================================================================
section("5. The conditional expression (ternary)")

# `a if cond else b` is an EXPRESSION: it produces a value, so it can sit
# on the right of `=`, inside an f-string, or in a function call.
label = "hot" if cpu_temp > 70 else "ok"
demo("label")
demo("f\"fan {'on' if cpu_temp > 70 else 'off'}\"")

# Don't nest them. This is legal and unreadable:
demo("'a' if cpu_temp > 80 else 'b' if cpu_temp > 60 else 'c'")
note("Two levels deep? Use if/elif instead.")

# `x or default` is a common shortcut for "use default if x is falsy".
# It bites when a legit value is falsy (0, '', []):
port = 0
demo("port or 8080")                                   # 0 silently replaced!
demo("port if port is not None else 8080")             # explicit, correct

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_grade(score: int) -> str:
    """
    Return a letter grade: 90 and above -> 'A', 80-89 -> 'B', 70-79 -> 'C',
    below 70 -> 'F'. ex_grade(85) -> 'B'. Boundaries are inclusive:
    ex_grade(90) -> 'A', ex_grade(69) -> 'F'.
    """
    todo()


def ex_fizzbuzz_one(n: int) -> str:
    """
    Return 'FizzBuzz' if n is divisible by both 3 and 5, 'Fizz' if only by 3,
    'Buzz' if only by 5, otherwise the number as a string.
    ex_fizzbuzz_one(9) -> 'Fizz', ex_fizzbuzz_one(7) -> '7'.
    Hint: test the 15 case first — think about why.
    """
    todo()


def ex_clamp(x: float, lo: float, hi: float) -> float:
    """
    Return x limited to the range [lo, hi]: lo if x < lo, hi if x > hi,
    otherwise x itself. ex_clamp(120, 0, 100) -> 100. Try to write it as
    one or two conditional expressions, or with min()/max().
    """
    todo()


def ex_describe_temp(celsius: float | None) -> str:
    """
    Return 'no reading' if celsius is None, 'freezing' if <= 0, 'cold' if
    < 15, 'warm' if < 28, otherwise 'hot'. ex_describe_temp(20.5) -> 'warm'.
    Careful: 0.0 is a real reading (and it's falsy!) — use a guard clause.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("grade A", ex_grade, "A", 93)
check("grade boundary 90", ex_grade, "A", 90)
check("grade boundary 79", ex_grade, "C", 79)
check("grade F", ex_grade, "F", 12)
check("fizzbuzz 15", ex_fizzbuzz_one, "FizzBuzz", 15)
check("fizzbuzz 10", ex_fizzbuzz_one, "Buzz", 10)
check("fizzbuzz 7", ex_fizzbuzz_one, "7", 7)
check("clamp high", ex_clamp, 100, 120, 0, 100)
check("clamp low", ex_clamp, 0, -3, 0, 100)
check("clamp inside", ex_clamp, 42, 42, 0, 100)
check("describe warm", ex_describe_temp, "warm", 20.5)
check("describe None", ex_describe_temp, "no reading", None)
check("describe 0.0 is freezing (not missing)", ex_describe_temp, "freezing", 0.0)
check("describe hot boundary", ex_describe_temp, "hot", 28)

summary()
