"""
Recursion: functions that call themselves

Base case and recursive case, what the call stack is doing, the recursion
limit, naive vs memoized Fibonacci, walking nested lists/dicts, and when
a loop is simply better. You should know lessons 01-03, lists and dicts.
Recursion is the natural tool for anything tree-shaped: file systems,
JSON, parsed expressions, nested configs.
"""

import sys
import time

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Base case + recursive case
# ===========================================================================
section("1. Base case + recursive case")

# Every recursive function needs (1) a BASE case that returns without
# recursing and (2) a recursive case that moves TOWARDS the base case.
def countdown(n):
    if n == 0:                       # base case
        return ["liftoff"]
    return [n] + countdown(n - 1)    # recursive case: smaller problem

demo("countdown(3)")

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

demo("factorial(5)")
demo("factorial(20)")

# Forget the base case and you recurse forever (until Python stops you):
def no_base(n):
    return no_base(n - 1)
demo("no_base(5)")                   # RecursionError, caught by demo()

# ===========================================================================
# 2. The call stack
# ===========================================================================
section("2. The call stack")

# Each call gets its own frame (its own local variables) stacked on top of
# the caller's. Nothing is multiplied until the deepest call returns.
def factorial_traced(n, depth=0):
    print(f"  {'  ' * depth}factorial({n})")
    if n <= 1:
        print(f"  {'  ' * depth}-> 1")
        return 1
    result = n * factorial_traced(n - 1, depth + 1)
    print(f"  {'  ' * depth}-> {result}")
    return result

factorial_traced(4)

# ===========================================================================
# 3. The recursion limit
# ===========================================================================
section("3. The recursion limit")

demo("sys.getrecursionlimit()")      # default 1000 frames

def depth(n):
    return 0 if n == 0 else 1 + depth(n - 1)

demo("depth(900)")
demo("depth(100_000)")               # RecursionError
note("You CAN raise the limit with sys.setrecursionlimit, but a function",
     "that needs it is usually a loop in disguise (section 6).")

# ===========================================================================
# 4. Fibonacci: naive vs memoized
# ===========================================================================
section("4. Fibonacci: naive vs memoized")

calls = 0

def fib(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)   # TWO recursive calls -> exponential blow-up

t0 = time.perf_counter()
value = fib(22)
naive_ms = (time.perf_counter() - t0) * 1000
print(f"  fib(22) = {value} after {calls} calls, {naive_ms:.1f} ms")

# Memoization: remember results in a dict so each n is computed once.
def fib_memo(n, memo={}):            # a mutable default used ON PURPOSE as a cache
    if n in memo:
        return memo[n]
    if n < 2:
        return n
    memo[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return memo[n]

t0 = time.perf_counter()
value = fib_memo(22)
memo_ms = (time.perf_counter() - t0) * 1000
print(f"  fib_memo(22) = {value}, {memo_ms:.3f} ms")
demo("fib_memo(90)")                 # instant; naive fib(90) would take centuries
note("functools.lru_cache does this with one decorator line — chapter 11.")

# ===========================================================================
# 5. Walking nested data
# ===========================================================================
section("5. Walking nested data")

# Recursion shines when data nests to unknown depth.
def flatten(items):
    out = []
    for x in items:
        if isinstance(x, list):
            out.extend(flatten(x))   # recurse into the sublist
        else:
            out.append(x)
    return out

demo("flatten([1, [2, [3, [4]], 5], []])")

config = {"net": {"dns": ["1.1.1.1"], "mtu": 1500}, "disks": {"sda": 931, "nvme": {"n1": 1863}}}

def sum_numbers(node):
    if isinstance(node, dict):
        return sum(sum_numbers(v) for v in node.values())
    if isinstance(node, list):
        return sum(sum_numbers(v) for v in node)
    return node if isinstance(node, (int, float)) else 0

demo("sum_numbers(config)")

def find_path(node, target, path=()):
    """Return the tuple of keys leading to target, or None."""
    if node == target:
        return path
    if isinstance(node, dict):
        for k, v in node.items():
            found = find_path(v, target, path + (k,))
            if found is not None:
                return found
    return None

demo("find_path(config, 1863)")
demo("find_path(config, 7)")

# ===========================================================================
# 6. When to use a loop instead
# ===========================================================================
section("6. When to use a loop instead")

# Linear recursion (one call per step, no branching) is a loop. Python has
# no tail-call optimisation, so the loop is faster AND can't hit the limit.
def sum_rec(nums):
    return 0 if not nums else nums[0] + sum_rec(nums[1:])   # also copies the list each call!

def sum_loop(nums):
    total = 0
    for n in nums:
        total += n
    return total

demo("sum_rec(list(range(500)))")
demo("sum_loop(list(range(500_000)))")
demo("sum_rec(list(range(5_000)))")  # RecursionError

# Deep trees? Convert to an explicit stack — same logic, no frame limit.
def flatten_iter(items):
    out, stack = [], [iter(items)]
    while stack:
        for x in stack[-1]:
            if isinstance(x, list):
                stack.append(iter(x))
                break
            out.append(x)
        else:
            stack.pop()
    return out

demo("flatten_iter([1, [2, [3, [4]], 5], []])")
note("Recursion for trees and divide-and-conquer; loops for sequences.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_power(base: float, exp: int) -> float:
    """base ** exp for exp >= 0, recursively (base case exp == 0 -> 1).
    ex_power(2, 10) -> 1024. No ** or loops."""
    todo()


def ex_flatten_deep(nested: list) -> list:
    """Flatten lists nested to ANY depth. ex_flatten_deep([1, [2, [3, []]]])
    -> [1, 2, 3]. [] -> []."""
    todo()


def ex_count_leaves(tree: dict) -> int:
    """
    Count the non-dict values in a nested dict.
    ex_count_leaves({'a': 1, 'b': {'c': 2, 'd': {'e': 3}}}) -> 3. {} -> 0.
    """
    todo()


def ex_path_to(tree: dict, target) -> list | None:
    """
    List of keys leading to the first value == target (dict insertion
    order), or None. ex_path_to({'a': {'b': 5}, 'c': 5}, 5) -> ['a', 'b'].
    Hint: build the path as you go down, like find_path above.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("power 2^10", ex_power, 1024, 2, 10)
check("power x^0", ex_power, 1, 7, 0)
check("flatten_deep", ex_flatten_deep, [1, 2, 3], [1, [2, [3, []]]])
check("flatten_deep empty", ex_flatten_deep, [], [])
check("count_leaves", ex_count_leaves, 3, {"a": 1, "b": {"c": 2, "d": {"e": 3}}})
check("count_leaves empty", ex_count_leaves, 0, {})
check("path_to nested", ex_path_to, ["a", "b"], {"a": {"b": 5}, "c": 5}, 5)
check("path_to top level", ex_path_to, ["c"], {"a": {"b": 1}, "c": 5}, 5)
check("path_to missing", ex_path_to, None, {"a": {"b": 1}}, 9)

summary()
