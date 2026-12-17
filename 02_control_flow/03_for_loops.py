"""
for loops: iterate over anything

`for` walks through the items of a collection one at a time. You'll iterate
lists, strings and dicts, generate numbers with `range`, pair things up with
`enumerate` and `zip`, flip order with `reversed`/`sorted`, nest loops, and
use the loop `else`. You should know lists and dicts exist (chapter 03 goes
deep). Most Python you read is one `for` loop after another — fluency here
pays off every day.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. for walks a collection
# ===========================================================================
section("1. for walks a collection")

# No index, no counter. The loop variable is bound to each item in turn.
playlist = ["Blue Monday", "Hey Jude", "Atmosphere"]
for track in playlist:
    print(f"  now playing: {track}")

# Strings iterate character by character:
for ch in "storage-01":
    print(f"  [{ch}]", end="")
print()

# Iterating a dict gives its KEYS. Ask for .items() to get key AND value.
loads = {"storage-01": 0.4, "gateway-01": 1.7, "app-01": 3.2}
for name in loads:
    print(f"  key only: {name}")
for name, load in loads.items():          # this is tuple *unpacking* per item
    print(f"  {name:<12} load {load}")
demo("list(loads.values())")

# ===========================================================================
# 2. range
# ===========================================================================
section("2. range")

# range(stop) / range(start, stop) / range(start, stop, step). The stop is
# EXCLUDED. It's lazy — it doesn't build a list — so range(10**9) is cheap.
demo("list(range(5))")
demo("list(range(2, 10, 3))")
demo("list(range(10, 0, -2))")
demo("range(10**9)[-1]")              # no list was built to answer this

for i in range(3):
    print(f"  attempt {i + 1}")

# Anti-pattern: `for i in range(len(x))` just to get x[i]. Use enumerate.
for i in range(len(playlist)):
    pass                                      # (don't do this)

# ===========================================================================
# 3. enumerate and zip
# ===========================================================================
section("3. enumerate and zip")

# enumerate gives (index, item) pairs. `start=` sets the first index.
for n, track in enumerate(playlist, start=1):
    print(f"  {n}. {track}")

# zip walks several sequences in lockstep and STOPS at the shortest one.
names = ["storage-01", "gateway-01", "app-01", "build-01"]
ips = ["10.20.1.5", "10.20.1.3", "10.20.1.31"]
for name, ip in zip(names, ips):
    print(f"  {name} -> {ip}")
demo("len(list(zip(names, ips)))")            # build-01 silently dropped!
demo("list(zip(names, ips, strict=True))")    # 3.10+: raise instead of drop
demo("dict(zip(names, ips))")                 # the classic way to build a dict

# ===========================================================================
# 4. reversed and sorted
# ===========================================================================
section("4. reversed and sorted")

demo("list(reversed(playlist))")
demo("sorted(playlist)")                      # NEW sorted list ...
demo("playlist")                              # ... original untouched
demo("sorted(loads, key=loads.get, reverse=True)")   # keys ordered by value
for name in sorted(loads, key=loads.get, reverse=True):
    print(f"  {name} ({loads[name]})")

# ===========================================================================
# 5. Nested loops
# ===========================================================================
section("5. Nested loops")

# The inner loop runs completely for every single pass of the outer loop.
for row in range(1, 4):
    line = ""
    for col in range(1, 4):
        line += f"{row * col:>4}"
    print(" " + line)

# `break` only leaves the INNERMOST loop. To escape both, put the loops in a
# function and `return`, or use a flag (lesson 05 shows nicer options).
note("itertools.product(a, b) flattens two nested loops into one — chapter 10.")

# ===========================================================================
# 6. for ... else
# ===========================================================================
section("6. for ... else")

# Same rule as while: `else` runs if the loop was NOT ended by `break`.
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    else:                      # no divisor found
        return True

demo("[n for n in range(20) if is_prime(n)]")

# ===========================================================================
# 7. Don't modify a list while iterating it
# ===========================================================================
section("7. Don't modify a list while iterating it")

# Removing items shifts everything left, so the loop skips the next one.
readings = [1, -2, -3, 4, -5]
for r in readings:
    if r < 0:
        readings.remove(r)
demo("readings")                   # -3 survived! It was skipped.
note("Build a NEW list instead: [r for r in readings if r >= 0]",
     "or iterate over a copy: for r in readings[:]")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_total_load(loads: dict) -> float:
    """Sum all the values of a dict with a for loop. ex_total_load({'a': 1.5,
    'b': 2.0}) -> 3.5. Empty dict -> 0."""
    todo()


def ex_index_of_max(nums: list) -> int | None:
    """
    Return the index of the largest value (first one if tied), or None for
    an empty list. Use enumerate, not nums.index(max(nums)).
    ex_index_of_max([3, 9, 2, 9]) -> 1.
    """
    todo()


def ex_pair_up(names: list, ips: list) -> list:
    """
    Return a list of 'name=ip' strings pairing items by position; extra
    items in the longer list are ignored. ex_pair_up(['a', 'b'], ['1'])
    -> ['a=1'].
    """
    todo()


def ex_first_missing(expected: list, present: list) -> str:
    """
    Return the first item of `expected` that is NOT in `present`, or the
    string 'all present'. Use a for/else. ex_first_missing(['storage-01', 'build-01'],
    ['storage-01']) -> 'build-01'.
    """
    todo()


def ex_transpose(grid: list) -> list:
    """
    Swap rows and columns of a rectangular list of lists using nested
    loops (or zip — look it up). ex_transpose([[1, 2, 3], [4, 5, 6]])
    -> [[1, 4], [2, 5], [3, 6]]. Empty grid -> [].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("total_load", ex_total_load, 3.5, {"a": 1.5, "b": 2.0})
check("total_load empty", ex_total_load, 0, {})
check("index_of_max", ex_index_of_max, 1, [3, 9, 2, 9])
check("index_of_max empty", ex_index_of_max, None, [])
check("pair_up", ex_pair_up, ["a=1"], ["a", "b"], ["1"])
check("pair_up equal", ex_pair_up, ["storage-01=5", "build-01=30"], ["storage-01", "build-01"], ["5", "30"])
check("first_missing", ex_first_missing, "build-01", ["storage-01", "build-01"], ["storage-01"])
check("first_missing all", ex_first_missing, "all present", ["storage-01"], ["storage-01", "build-01"])
check("transpose", ex_transpose, [[1, 4], [2, 5], [3, 6]], [[1, 2, 3], [4, 5, 6]])
check("transpose empty", ex_transpose, [], [])

summary()
