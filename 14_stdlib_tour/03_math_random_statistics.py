"""
math, random, secrets, statistics, decimal, fractions

Numbers beyond `+` and `/`. This lesson tours the math module, the two
random modules (and why there are two), quick descriptive statistics, and
the exact-arithmetic types Decimal and Fraction. You should know that
0.1 + 0.2 != 0.3 (Chapter 01) — here you learn what to do about it.
Why it matters: money, rounding and "random" tokens are places where the
default float/random tools are subtly wrong.
"""

import math
import random
import secrets
import statistics
from decimal import ROUND_HALF_UP, Decimal, getcontext
from fractions import Fraction

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. math essentials
# ===========================================================================
section("1. math essentials")

demo("math.sqrt(2), math.pi, math.e")
demo("math.floor(-2.5), math.ceil(-2.5)")      # floor goes DOWN, ceil goes UP
demo("math.trunc(-2.5), int(-2.5)")            # both chop toward zero
demo("round(2.5), round(3.5)")                 # banker's rounding: to the EVEN neighbour
demo("0.1 + 0.2 == 0.3")
demo("math.isclose(0.1 + 0.2, 0.3)")           # the right way to compare floats
acc = 0.0
for _ in range(10):
    acc += 0.1                                 # ten tiny errors add up
demo("acc == 1.0, acc")
demo("math.fsum([0.1] * 10) == 1.0")           # fsum tracks the lost bits: exact
demo("sum([0.1] * 10) == 1.0")                 # True since 3.12 (sum() compensates); False on 3.11!
demo("math.gcd(12, 18), math.lcm(4, 6)")
demo("math.prod([2, 3, 4]), math.comb(5, 2), math.perm(5, 2)")
demo("math.inf > 10**100, -math.inf < 0")
demo("math.nan == math.nan")                   # nan is not equal to ANYTHING
demo("math.isnan(float('nan'))")
demo("math.log(100, 10), math.log2(8), math.log10(1000)")
demo("math.sqrt(-1)")                          # ValueError (use cmath for complex)

# ===========================================================================
# 2. random: reproducible pseudo-randomness
# ===========================================================================
section("2. random: reproducible pseudo-randomness")

# random is a deterministic generator (Mersenne Twister). Seed it and you get
# the same sequence every run — great for tests and simulations.
random.seed(42)
demo("random.random()")                        # float in [0.0, 1.0)
demo("random.randint(1, 6)")                   # INCLUSIVE both ends (unlike range)
demo("random.randrange(1, 6)")                 # like range: 6 excluded
demo("random.uniform(18.0, 24.0)")
hosts = ["storage-01", "gateway-01", "app-01", "build-01"]
demo("random.choice(hosts)")
demo("random.choices(hosts, weights=[5, 1, 1, 1], k=3)")   # with replacement
demo("random.sample(hosts, k=2)")                           # without replacement
demo("random.shuffle(hosts)")                  # in place -> returns None! common trap
demo("hosts")
# Prefer your own Random instance when a library shouldn't disturb global state:
rng = random.Random(7)
demo("rng.randint(1, 100)")
demo("random.Random(7).randint(1, 100) == rng.randint(1, 100)")  # False: rng has advanced

# ===========================================================================
# 3. secrets: when randomness must be unguessable
# ===========================================================================
section("3. secrets: when randomness must be unguessable")

# random is predictable by design. For passwords, tokens, keys use secrets,
# which reads from the OS's cryptographic source.
demo("len(secrets.token_hex(16))")             # 16 bytes -> 32 hex chars
demo("len(secrets.token_urlsafe(16)) >= 20")
demo("secrets.choice('abcdef') in 'abcdef'")
demo("secrets.randbelow(10) < 10")
demo("secrets.compare_digest('abc', 'abc')")   # constant-time string compare for secrets
note("Never build a password reset token from random.*; use secrets.token_urlsafe().")

# ===========================================================================
# 4. statistics: quick descriptive numbers
# ===========================================================================
section("4. statistics: quick descriptive numbers")

temps = [21.5, 21.7, 22.0, 22.4, 35.9]         # one sensor glitch at the end
demo("statistics.mean(temps)")
demo("statistics.median(temps)")               # robust to the outlier
demo("statistics.fmean(temps)")                # faster, always float
demo("statistics.mode([1, 1, 2, 3])")
demo("statistics.multimode([1, 1, 2, 2, 3])")
demo("round(statistics.stdev(temps), 3)")      # SAMPLE std dev (n-1)
demo("round(statistics.pstdev(temps), 3)")     # POPULATION std dev (n)
demo("statistics.stdev([5.0])")                # StatisticsError: needs 2 points
demo("statistics.mean([])")                    # StatisticsError
demo("statistics.quantiles(temps, n=4)")

# ===========================================================================
# 5. decimal: exact base-10 arithmetic
# ===========================================================================
section("5. decimal: exact base-10 arithmetic")

# Floats are binary fractions; 0.1 cannot be represented exactly. Decimal
# stores base-10 digits, so money works. Always construct from a STRING.
demo("Decimal('0.1') + Decimal('0.2')")
demo("Decimal(0.1)")                           # you passed the inexact float in!
demo("Decimal('0.1') + Decimal('0.2') == Decimal('0.3')")
demo("Decimal('1.005').quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)")  # 1.01, like school
demo("round(1.005, 2)")                        # 1.0 — the float is really 1.00499999...
demo("getcontext().prec")                      # significant digits for * and /
demo("Decimal(1) / Decimal(3)")
demo("Decimal('10.50').normalize(), Decimal('10.50') * 3")   # trailing zeros are kept unless you ask
demo("Decimal('2.50') + 1.5")                  # TypeError: Decimal + float is refused

# ===========================================================================
# 6. fractions: exact rational numbers
# ===========================================================================
section("6. fractions: exact rational numbers")

demo("Fraction(1, 3) + Fraction(1, 6)")
demo("Fraction('0.1') + Fraction('0.2') == Fraction(3, 10)")
demo("Fraction(0.1)")                          # again: the float's true value
demo("Fraction(0.1).limit_denominator(10)")    # closest 'nice' fraction
demo("Fraction(3, 4) * 2, float(Fraction(3, 4))")
note("Decimal for money/reporting; Fraction for ratios that must stay exact;",
     "float for science and speed, compared with math.isclose.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_round_half_up(x: float, places: int) -> float:
    """
    Round like a human (0.5 always goes up) and return a float.
    Hint: Decimal(str(x)).quantize(...) with ROUND_HALF_UP.
    ex_round_half_up(2.5, 0) -> 3.0        (built-in round gives 2)
    ex_round_half_up(2.675, 2) -> 2.68     (built-in round gives 2.67)
    """
    todo()


def ex_dice_rolls(n: int, seed: int) -> list:
    """
    Return n dice rolls (ints 1..6) from a PRIVATE random.Random(seed) so the
    result is reproducible and global random state is untouched.
    ex_dice_rolls(3, 1) -> three ints in 1..6, same every time for seed 1
    """
    todo()


def ex_summarize(readings: list) -> dict:
    """
    Return {"mean": m, "median": md, "stdev": s} each rounded to 2 places.
    A single reading has stdev 0.0 (statistics.stdev would raise — handle it).
    ex_summarize([1, 2, 3, 4]) -> {'mean': 2.5, 'median': 2.5, 'stdev': 1.29}
    """
    todo()


def ex_exact_total(prices: list) -> str:
    """
    Sum a list of price STRINGS exactly and return the total as a string.
    ex_exact_total(["0.10", "0.20"]) -> '0.30'
    ex_exact_total(["1.005", "0.005"]) -> '1.010'
    ex_exact_total([]) -> '0'
    """
    todo()


def ex_token(n_bytes: int) -> str:
    """
    Return a cryptographically secure hex token of n_bytes random bytes
    (so the string is 2*n_bytes characters long). Two calls must differ.
    ex_token(4) -> e.g. 'a3f91c02'
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("round_half_up 2.5", ex_round_half_up, 3.0, 2.5, 0)
check("round_half_up 2.675", ex_round_half_up, 2.68, 2.675, 2)
check("round_half_up 1.005", ex_round_half_up, 1.01, 1.005, 2)
check("dice_rolls shape", ex_dice_rolls, lambda r: len(r) == 5 and all(v in range(1, 7) for v in r), 5, 1)
check("dice_rolls reproducible", lambda: ex_dice_rolls(10, 42) == ex_dice_rolls(10, 42), True)
check("dice_rolls leaves global random alone",
      lambda: (random.seed(0), ex_dice_rolls(5, 9), random.random())[2] == (random.seed(0), random.random())[1], True)
check("summarize", ex_summarize, {"mean": 2.5, "median": 2.5, "stdev": 1.29}, [1, 2, 3, 4])
check("summarize single", ex_summarize, {"mean": 7.0, "median": 7.0, "stdev": 0.0}, [7])
check("exact_total", ex_exact_total, "0.30", ["0.10", "0.20"])
check("exact_total tiny", ex_exact_total, "1.010", ["1.005", "0.005"])
check("exact_total empty", ex_exact_total, "0", [])
check("token length", ex_token, lambda t: len(t) == 8 and all(c in "0123456789abcdef" for c in t), 4)
check("token unique", lambda: ex_token(16) != ex_token(16), True)

summary()
