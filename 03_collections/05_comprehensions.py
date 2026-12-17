"""
Comprehensions: build collections in one expression

List, dict and set comprehensions, filtering with `if`, nesting, the
generator-expression cousin, and — just as important — when a plain loop
is the better choice. You should know for loops, lists, dicts and sets.
Comprehensions are the most Pythonic thing in Python; writing them well
(and not over-using them) is a big part of reading like a native.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. List comprehensions: loop -> expression
# ===========================================================================
section("1. List comprehensions: loop -> expression")

readings = [0.4, 1.7, 0.9, 3.2, 2.1]

# The loop version builds a list by appending:
doubled = []
for r in readings:
    doubled.append(r * 2)
demo("doubled")

# The comprehension says the same thing in one expression. Read it as:
# "r * 2  FOR EACH r IN readings".
demo("[r * 2 for r in readings]")

# A trailing `if` FILTERS items (keeps the ones where it's true):
demo("[r for r in readings if r > 1]")

# An if/else BEFORE the `for` is the conditional expression: it maps every
# item to one of two values. Position tells you which is which.
demo("['high' if r > 1 else 'low' for r in readings]")
demo("[round(r) for r in readings if r > 1 if r < 3]")   # two filters = `and`

# ===========================================================================
# 2. Dict and set comprehensions
# ===========================================================================
section("2. Dict and set comprehensions")

hosts = ["storage-01", "gateway-01", "app-01"]
demo("{h: len(h) for h in hosts}")                     # dict: key: value
demo("{h.upper(): i for i, h in enumerate(hosts)}")
ips = {"storage-01": "10.20.1.5", "gateway-01": "10.20.1.3"}
demo("{ip: host for host, ip in ips.items()}")         # invert a dict
demo("{len(h) for h in hosts}")                        # set: no duplicates
demo("{h[0] for h in hosts}")
note("Braces + colon = dict comp. Braces, no colon = set comp.")

# ===========================================================================
# 3. Nested comprehensions
# ===========================================================================
section("3. Nested comprehensions")

# Multiple `for` clauses read in the SAME order as nested loops:
grid = [[1, 2, 3], [4, 5, 6]]
flat = []
for row in grid:
    for cell in row:
        flat.append(cell)
demo("flat")
demo("[cell for row in grid for cell in row]")        # outer loop first

# Each `for` can have its own `if`, and later clauses can use earlier names:
demo("[cell for row in grid if sum(row) > 6 for cell in row if cell % 2 == 0]")

# A comprehension INSIDE the expression builds nested structure:
demo("[[0] * 3 for _ in range(2)]")                   # safe 2x3 grid (no aliasing)
demo("[[r * c for c in range(1, 4)] for r in range(1, 3)]")
demo("list(zip(*grid))")                               # transpose, for comparison

# ===========================================================================
# 4. Generator expressions (preview)
# ===========================================================================
section("4. Generator expressions (preview)")

# Drop the brackets and you get a GENERATOR: it produces items one at a
# time, on demand, without building a list. Perfect to feed sum/any/all/max.
demo("sum(r * r for r in readings)")                  # no extra parens needed
demo("any(r > 3 for r in readings)")
demo("max(len(h) for h in hosts)")
gen = (h.upper() for h in hosts)
demo("gen")                                            # not a list — a generator
demo("next(gen)")
demo("list(gen)")                                      # the REST (already past 'STORAGE-01')
demo("list(gen)")                                      # exhausted: one pass only
note("Chapter 10 covers generators fully. For now: use () when the result",
     "is consumed once, [] when you need to index, reuse or print it.")

# ===========================================================================
# 5. Scope: the loop variable doesn't leak
# ===========================================================================
section("5. Scope: the loop variable doesn't leak")

for leaky in range(3):
    pass
demo("leaky")                        # a for statement leaves its variable behind
demo("[tidy for tidy in range(3)]")
demo("tidy")                         # a comprehension doesn't -> NameError

# ===========================================================================
# 6. When NOT to use a comprehension
# ===========================================================================
section("6. When NOT to use a comprehension")

# 1. For side effects. This builds a useless list of Nones:
demo("[print('  side effect', h) for h in hosts[:1]]")
#    Write the loop. Reviewers will thank you.

# 2. When it stops being one readable line. Compare:
demo("[(h, i) for h in hosts if 'a' in h for i in range(3) if i % 2 == 0 if h != 'gateway-01']")
#    vs two loops with named intermediates. If you need to break it over
#    more than two lines, or you need `break`, use a loop.

# 3. When the expression is heavy and used twice — see := in chapter 02.
#    If you need a mutable default, a dict of lists, etc, remember:
demo("{k: [] for k in hosts}")       # fresh list per key (vs dict.fromkeys)

note("Rules: one transform + one filter = comprehension. Anything that",
     "needs a comment to explain = loop. Nesting deeper than two = loop.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_squares_of_evens(nums: list) -> list:
    """Squares of the even numbers only, in order, as one list comprehension.
    ex_squares_of_evens([1, 2, 3, 4]) -> [4, 16]. [] -> []."""
    todo()


def ex_name_lengths(names: list) -> dict:
    """Dict comprehension: name -> its length, lowercased keys.
    ex_name_lengths(['STORAGE-01', 'gateway-01']) -> {'storage-01': 10, 'gateway-01': 10}."""
    todo()


def ex_flatten(grid: list) -> list:
    """Flatten one level: ex_flatten([[1, 2], [], [3]]) -> [1, 2, 3].
    Nested comprehension, outer loop first."""
    todo()


def ex_initials(names: list) -> set:
    """Set of uppercase first letters of the non-empty names.
    ex_initials(['storage-01', 'gateway-01', '', 'nvr']) -> {'S', 'G', 'N'}."""
    todo()


def ex_pairs_summing_to(nums: list, target: int) -> set:
    """
    Set of (a, b) tuples with a < b, a and b from nums at different
    positions, a + b == target. ex_pairs_summing_to([1, 2, 3, 4], 5)
    -> {(1, 4), (2, 3)}. Hint: two for clauses over enumerate(nums).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("squares_of_evens", ex_squares_of_evens, [4, 16], [1, 2, 3, 4])
check("squares_of_evens empty", ex_squares_of_evens, [], [])
check("name_lengths", ex_name_lengths, {"storage-01": 10, "gateway-01": 10}, ["STORAGE-01", "gateway-01"])
check("flatten", ex_flatten, [1, 2, 3], [[1, 2], [], [3]])
check("flatten empty", ex_flatten, [], [])
check("initials", ex_initials, {"S", "G", "N"}, ["storage-01", "gateway-01", "", "nvr"])
check("pairs_summing_to", ex_pairs_summing_to, {(1, 4), (2, 3)}, [1, 2, 3, 4], 5)
check("pairs_summing_to duplicates", ex_pairs_summing_to, {(2, 3)}, [2, 3, 2, 3], 5)
check("pairs_summing_to none", ex_pairs_summing_to, set(), [1, 1], 5)

summary()
