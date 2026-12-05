"""
while loops: repeat until a condition changes

`while` repeats a block as long as a condition holds. You'll meet `break`,
`continue`, the rarely-understood loop `else`, sentinel loops, and how to
guard against the loop that never ends. You should be comfortable with
`if` and basic arithmetic. Real code uses `while` for retries, polling,
and "keep going until the data runs out" — all of which can hang forever
if written carelessly.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The basic shape
# ===========================================================================
section("1. The basic shape")

# The condition is tested BEFORE every pass. Something in the body must
# move it towards False, or you have an infinite loop.
countdown = 3
while countdown > 0:
    print(f"  T-minus {countdown}")
    countdown -= 1                # same as: countdown = countdown - 1
print("  liftoff")
demo("countdown")                 # the variable survives after the loop

# Any truthy value works as a condition. Lists shrink to [] which is falsy:
queue = ["storage-01", "gateway-01", "app-01"]
while queue:
    print(f"  backing up {queue.pop(0)}")   # pop(0) removes the FIRST item

# ===========================================================================
# 2. break and continue
# ===========================================================================
section("2. break and continue")

# `break` leaves the loop immediately. `continue` skips the rest of the body
# and goes straight back to the condition test.
n = 0
while True:                       # deliberately infinite ...
    n += 1
    if n % 2 == 0:
        continue                  # skip even numbers
    if n > 7:
        break                     # ... until we break out
    print(f"  odd: {n}")
demo("n")

# Pitfall: `continue` before the counter update = infinite loop. This is
# the version above with the two lines swapped — do NOT run it:
#     n = 0
#     while n < 10:
#         if n % 2 == 0:
#             continue          # n never changes once it hits an even number
#         n += 1
note("Put the 'step' (n += 1) at the TOP of the body, or use a for loop.")

# ===========================================================================
# 3. Loop else: 'no break happened'
# ===========================================================================
section("3. Loop else: 'no break happened'")

# A `while` (and `for`) can have an `else`. It runs when the loop finishes
# NORMALLY — i.e. the condition became false. It does NOT run after `break`.
# Think of it as "nobreak". It's perfect for searches.
hosts = ["storage-01", "gateway-01", "build-01"]
i = 0
while i < len(hosts):
    if hosts[i] == "app-01":
        print("  found app-01")
        break
    i += 1
else:
    print("  app-01 not in list")     # runs because the loop exhausted

i = 0
while i < len(hosts):
    if hosts[i] == "gateway-01":
        print("  found gateway-01")
        break
    i += 1
else:
    print("  (not printed — we broke out)")

# ===========================================================================
# 4. Sentinel loops
# ===========================================================================
section("4. Sentinel loops")

# A *sentinel* is a special value meaning "stop". `while True` + `break`
# is the standard Python shape when the stop test lives in the middle of
# the body. Here the "input" is simulated with an iterator so the lesson
# never blocks waiting for a keyboard.
lines = iter(["ping storage-01", "ping gateway-01", "quit", "never reached"])
while True:
    line = next(lines, None)          # None when the iterator is exhausted
    if line is None or line == "quit":
        break
    print(f"  executing: {line}")
note("Lesson 05 shows the walrus form: while (line := next(it, None)) is not None")

# ===========================================================================
# 5. Off-by-one and the infinite loop guard
# ===========================================================================
section("5. Off-by-one and the infinite loop guard")

# Index loops are easy to get wrong by one. `<=` here walks off the end:
def last_with_bug(items):
    i = 0
    while i <= len(items):            # should be <
        last = items[i]
        i += 1
    return last

demo("last_with_bug(['a', 'b'])")     # IndexError, caught by demo()

# When the end condition depends on data you don't control (a network
# reply, a maths sequence) add a hard cap so a bug can't hang the program.
def collatz_steps(n, max_steps=1000):
    steps = 0
    while n != 1:
        if steps >= max_steps:
            raise RuntimeError(f"gave up after {max_steps} steps")
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps

demo("collatz_steps(6)")
demo("collatz_steps(27)")
demo("collatz_steps(0)")              # would loop forever; the guard raises
note("A guard that raises is better than a program that silently hangs.")

# ===========================================================================
# 6. while vs for
# ===========================================================================
section("6. while vs for")

note("Use `for` when you know WHAT to iterate over (a list, a range, a file).",
     "Use `while` when you only know WHEN to stop (retry until success,",
     "shrink until empty, poll until ready).",
     "If you're writing `i = 0 ... while i < len(x) ... i += 1`, you want `for`.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_digit_sum(n: int) -> int:
    """
    Return the sum of the decimal digits of a non-negative int, using a
    while loop and // and % (no str()). ex_digit_sum(1234) -> 10.
    Edge: ex_digit_sum(0) -> 0.
    """
    todo()


def ex_collatz_length(n: int) -> int:
    """
    Number of steps for the Collatz sequence to reach 1, where a step is
    n -> n // 2 (even) or n -> 3n + 1 (odd). ex_collatz_length(6) -> 8
    (6 3 10 5 16 8 4 2 1). ex_collatz_length(1) -> 0.
    """
    todo()


def ex_first_repeat(items: list) -> object:
    """
    Walk items left to right with an index and a while loop; return the
    first element that has already appeared earlier, or None if there is
    no repeat. ex_first_repeat([3, 1, 4, 1, 5, 3]) -> 1.
    Hint: keep a `seen` list (sets come in chapter 03).
    """
    todo()


def ex_smallest_power(base: int, limit: int) -> int | None:
    """
    Return the smallest exponent k >= 0 such that base ** k > limit.
    ex_smallest_power(2, 100) -> 7  (2**7 = 128). ex_smallest_power(2, 0) -> 0.
    GUARD: if base <= 1 the loop could never finish — return None instead.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("digit_sum 1234", ex_digit_sum, 10, 1234)
check("digit_sum 0", ex_digit_sum, 0, 0)
check("collatz 6", ex_collatz_length, 8, 6)
check("collatz 1", ex_collatz_length, 0, 1)
check("collatz 27 (111 steps)", ex_collatz_length, 111, 27)
check("first_repeat found", ex_first_repeat, 1, [3, 1, 4, 1, 5, 3])
check("first_repeat none", ex_first_repeat, None, ["a", "b", "c"])
check("first_repeat empty", ex_first_repeat, None, [])
check("smallest_power 2,100", ex_smallest_power, 7, 2, 100)
check("smallest_power 2,0", ex_smallest_power, 0, 2, 0)
check("smallest_power guard base 1", ex_smallest_power, None, 1, 100)

summary()
