"""
Dynamic programming: memos and tables

How to stop a program from solving the same small question again and again.
You should be comfortable with functions, recursion, lists and dicts.
It matters in real code whenever a big answer is built from smaller ones
that repeat, such as in cost planning or text comparison.
"""

from functools import cache

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why this is worth learning
# ===========================================================================
section("1. Why this is worth learning")

# A function that calls itself twice can end up asking the same question
# thousands of times. If you write each answer down the first time, the rest
# are lookups. That one habit is most of dynamic programming.

note("Solve each small question once, then reuse the answer.")

# ===========================================================================
# 2. Watching the repeats happen
# ===========================================================================
section("2. Watching the repeats happen")

# Here f(n) is f(n // 2) + f(n // 3), and f(0) is 1. The rule is made up so
# you can watch the calls. `calls` counts how often the function runs.
calls = 0

def plain(n):
    global calls
    calls += 1
    return 1 if n == 0 else plain(n // 2) + plain(n // 3)

demo("plain(10_000)")
demo("calls")

# ===========================================================================
# 3. Memo: remember each answer
# ===========================================================================
section("3. Memo: remember each answer")

# @cache stores the result for every argument it has seen. This is called
# memoization. The body of the function stays the same.
memo_calls = 0

@cache
def remembered(n):
    global memo_calls
    memo_calls += 1
    return 1 if n == 0 else remembered(n // 2) + remembered(n // 3)

demo("remembered(10_000)")
demo("memo_calls")
demo("remembered.cache_info()")

# ===========================================================================
# 4. Table: fill from the bottom up
# ===========================================================================
section("4. Table: fill from the bottom up")

# You can also fill a list from the smallest question to the largest. Each
# entry only reads entries that are already filled in.
#
# Here you cut a ribbon into pieces. price[k] is what a piece of length k
# sells for, and best[n] is the most you can earn from length n.
price = {1: 1, 2: 5, 3: 8, 4: 9}
best = [0] * 9
for length in range(1, 9):
    best[length] = max(price[cut] + best[length - cut]
                       for cut in price if cut <= length)

demo("best")
note("Ask what the last choice was. Here it is the length of the last piece.")

# ===========================================================================
# 5. Keeping only what you still need
# ===========================================================================
section("5. Keeping only what you still need")

# If each step reads only the step before it, you do not need the whole list.
# This tracks a bank balance that gains 10 percent and then pays a fee.
balance = 100.0
for month in range(6):
    balance = balance * 1.10 - 5

demo("round(balance, 2)")

# ===========================================================================
# 6. The recursion limit
# ===========================================================================
section("6. The recursion limit")

# Python stops recursion after about 1000 nested calls. A memo does not change
# that for the first call, so for large inputs a table is safer.
@cache
def depth(n):
    return 0 if n == 0 else 1 + depth(n - 1)

demo("depth(100)")
demo("depth(100_000)")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_collatz_length(n: int) -> int:
    """
    Start at n. If it is even halve it, if odd use 3n + 1, until you reach 1.
    Return how many numbers you visit, counting n and 1.
    ex_collatz_length(6) -> 9   (6 3 10 5 16 8 4 2 1)
    """
    todo()


def ex_min_steps_to_one(n: int) -> int:
    """
    One step is: subtract 1, or halve an even number, or divide a multiple of
    3 by 3. Return the fewest steps from n to 1 (n >= 1).
    ex_min_steps_to_one(10) -> 3   (10 9 3 1). Build a table.
    """
    todo()


def ex_longest_rising_run(readings: list) -> int:
    """
    Length of the longest stretch of neighbouring readings where each is larger
    than the one before. An empty list gives 0.
    ex_longest_rising_run([3, 4, 5, 2, 6]) -> 3
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("collatz of 1", ex_collatz_length, 1, 1)
check("collatz of 6", ex_collatz_length, 9, 6)
check("collatz of 27", ex_collatz_length, 112, 27)
check("steps from 1", ex_min_steps_to_one, 0, 1)
check("steps from 10 (halving first is slower)", ex_min_steps_to_one, 3, 10)
check("steps from 100000", ex_min_steps_to_one, 18, 100_000)
check("rising run", ex_longest_rising_run, 3, [3, 4, 5, 2, 6])
check("rising run, empty", ex_longest_rising_run, 0, [])
check("rising run, flat", ex_longest_rising_run, 1, [7, 7, 7])

summary()
