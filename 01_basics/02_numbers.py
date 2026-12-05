"""
Numbers: int, float, and the operators that bite

Python has three built-in numeric types (int, float, complex) plus two in the
standard library for exact work (Decimal, Fraction). This lesson shows the
operators, the integer-vs-float split, and the classic float surprises you
will otherwise discover at 2 a.m. in production.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Arithmetic operators
# ===========================================================================
section("1. Arithmetic operators")

demo("7 + 3")
demo("7 - 3")
demo("7 * 3")
demo("7 / 3")            # TRUE division: always a float, even 6 / 3 -> 2.0
demo("6 / 3")
demo("7 // 3")           # FLOOR division: rounds toward negative infinity
demo("-7 // 3")          # -3, not -2! (floor of -2.33 is -3)
demo("7 % 3")            # modulo: remainder, sign follows the DIVISOR
demo("-7 % 3")           # 2 in Python (would be -1 in C/JS)
demo("2 ** 10")          # exponent
demo("2 ** -1")          # negative exponent -> float
demo("divmod(17, 5)")    # (quotient, remainder) in one call
note("Operator precedence is the maths one: ** then * / // % then + -.",
     "Use parentheses whenever a human might have to think.")
demo("-2 ** 2")          # -4, because ** binds tighter than unary minus
demo("(-2) ** 2")

# ===========================================================================
# 2. int: unlimited size
# ===========================================================================
section("2. int: unlimited size")

demo("2 ** 100")
demo("len(str(2 ** 1000))")
demo("1_000_000 + 1")    # underscores in literals for readability (3.6+)
demo("0b1010, 0o17, 0xFF")   # binary, octal, hex literals
demo("bin(10), hex(255)")
demo("int('ff', 16)")    # parse from any base 2..36
note("Ints never overflow in Python. They just get slower when huge.")

# ===========================================================================
# 3. float: fast, but approximate
# ===========================================================================
section("3. float: fast, but approximate")

demo("0.1 + 0.2")
demo("0.1 + 0.2 == 0.3")
note("Not a Python bug. Binary floats can't represent 0.1 exactly, the same",
     "way decimal can't represent 1/3. Every language with IEEE-754 does this.")
import math
demo("math.isclose(0.1 + 0.2, 0.3)")      # the right way to compare floats
demo("round(2.675, 2)")                    # 2.67, not 2.68 — representation again
demo("round(0.5), round(1.5), round(2.5)") # banker's rounding: to the even neighbour
demo("1e308 * 10")                         # inf, no exception
demo("float('inf') > 10 ** 400")
demo("float('nan') == float('nan')")       # NaN is never equal to anything
demo("1 / 0")                              # ZeroDivisionError (ints AND floats)

# ===========================================================================
# 4. Mixing and converting
# ===========================================================================
section("4. Mixing and converting")

demo("3 + 4.0")          # int + float -> float (int is 'promoted')
demo("type(3 + 4.0)")
demo("int(3.99)")        # truncates toward zero, does NOT round
demo("int(-3.99)")
demo("round(3.5)")
demo("math.floor(-3.5), math.ceil(-3.5)")
demo("abs(-7), max(3, 9, 1), min(3, 9, 1), sum([1, 2, 3])")
demo("pow(2, 10), pow(2, 10, 1000)")       # 3-arg pow = modular exponent

# ===========================================================================
# 5. When you need exactness
# ===========================================================================
section("5. When you need exactness")

from decimal import Decimal
from fractions import Fraction
demo("Decimal('0.1') + Decimal('0.2')")
demo("Decimal(0.1)")     # built from a float -> you get the float's true value
note("Build Decimals from STRINGS. Use them for money.")
demo("Fraction(1, 3) + Fraction(1, 6)")
demo("Fraction('0.1') * 3")

# ===========================================================================
# 6. bool is a subclass of int
# ===========================================================================
section("6. bool is a subclass of int")

demo("True + True")
demo("isinstance(True, int)")
demo("sum([True, False, True, True])")     # counts True values — a real idiom
demo("True == 1")
demo("type(True).__mro__")  # method resolution order: bool -> int -> object

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_is_even(n: int) -> bool:
    """Return True if n is even. ex_is_even(4) -> True, ex_is_even(-3) -> False."""
    todo()


def ex_seconds_to_hms(total: int) -> tuple:
    """
    Split a number of seconds into (hours, minutes, seconds).
    ex_seconds_to_hms(3725) -> (1, 2, 5). Use // and % (or divmod).
    """
    todo()


def ex_safe_average(numbers: list) -> float:
    """Return the mean of a list of numbers, or 0.0 if the list is empty.
    ex_safe_average([1, 2, 3, 4]) -> 2.5"""
    todo()


def ex_money_total(prices: list) -> str:
    """
    prices is a list of strings like '0.10', '0.20'. Return their exact sum as
    a string with two decimals, e.g. ['0.10', '0.20'] -> '0.30'.
    A float sum would give '0.30000000000000004'-ish; use Decimal.
    Hint: str(sum(Decimal(p) for p in prices)) is nearly the answer; check
    what happens with ['1', '2'].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("is_even 4", ex_is_even, True, 4)
check("is_even -3", ex_is_even, False, -3)
check("is_even 0", ex_is_even, True, 0)
check("seconds_to_hms", ex_seconds_to_hms, (1, 2, 5), 3725)
check("seconds_to_hms zero", ex_seconds_to_hms, (0, 0, 0), 0)
check("safe_average", ex_safe_average, 2.5, [1, 2, 3, 4])
check("safe_average empty", ex_safe_average, 0.0, [])
check("money_total", ex_money_total, "0.30", ["0.10", "0.20"])
check("money_total whole", ex_money_total, "3.00", ["1", "2"])

summary()
