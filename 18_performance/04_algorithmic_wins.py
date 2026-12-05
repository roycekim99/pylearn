"""
Algorithmic wins: caching, memoisation and killing quadratic loops

A better algorithm beats any micro-optimisation. This lesson shows the
five patterns that account for most real speedups: cache repeated calls,
recognise and remove O(n^2) loops, stream with generators instead of
building lists, exit early, and precompute. You should know chapter 10
(generators), chapter 11 (functools) and lesson 03. Why it matters:
these turn minutes into milliseconds; everything in lesson 05 turns
milliseconds into slightly fewer milliseconds.
"""

import time
import timeit
from functools import lru_cache, cache
from itertools import accumulate

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. lru_cache: pay once per distinct argument
# ===========================================================================
section("1. lru_cache: pay once per distinct argument")

calls = 0

def lookup_owner(host):
    global calls
    calls += 1
    time.sleep(0.001)                  # pretend this is a DNS / DB round trip
    return {"storage-01": "admin", "gateway-01": "admin"}.get(host, "unknown")

@lru_cache(maxsize=128)
def lookup_owner_cached(host):
    return lookup_owner(host)

hosts = ["storage-01", "gateway-01", "storage-01", "storage-01", "gateway-01", "build-01"] * 20
t0 = time.perf_counter(); [lookup_owner(h) for h in hosts]; t_plain = time.perf_counter() - t0
calls = 0
t0 = time.perf_counter(); [lookup_owner_cached(h) for h in hosts]; t_cached = time.perf_counter() - t0
demo("calls")                                  # only 3 real calls out of 120
demo("round(t_plain / t_cached) > 5")
demo("lookup_owner_cached.cache_info()")
lookup_owner_cached.cache_clear()
note("Arguments must be hashable (no lists/dicts). @cache (3.9+) is",
     "lru_cache(maxsize=None): unbounded, slightly faster. Caching a method",
     "keeps `self` alive forever; prefer cached_property or a module function.")

# ===========================================================================
# 2. Memoisation vs tabulation: fibonacci three ways
# ===========================================================================
section("2. Memoisation vs tabulation: fibonacci three ways")

def fib_naive(n):
    return n if n < 2 else fib_naive(n - 1) + fib_naive(n - 2)

@cache
def fib_memo(n):                               # top-down: recursion + cache
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)

def fib_table(n):                              # bottom-up: no recursion at all
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

demo("fib_naive(20), fib_memo(20), fib_table(20)")
demo("round(timeit.timeit(lambda: fib_naive(22), number=1), 4)")   # ~29k calls
demo("round(timeit.timeit(lambda: fib_memo(300), number=1), 6)")
demo("round(timeit.timeit(lambda: fib_table(300), number=1), 6)")
demo("fib_memo(900)")                          # warm cache from 300 -> only 600 new frames
demo("fib_memo.cache_clear() or fib_memo(5000)")   # cold deep recursion -> hits the limit
note("Naive is O(2^n): exponential. Memo and table are O(n). Tabulation",
     "wins when recursion depth is a risk (Python's limit is ~1000 frames).")

# ===========================================================================
# 3. Quadratic patterns hiding in plain sight
# ===========================================================================
section("3. Quadratic patterns hiding in plain sight")

seen_list = []
def dedupe_quadratic(items):
    out = []
    for x in items:
        if x not in out:                       # `in` on a growing LIST: O(n) each
            out.append(x)
    return out

def dedupe_linear(items):
    seen = set()
    out = []
    for x in items:
        if x not in seen:                      # O(1) each
            seen.add(x)
            out.append(x)
    return out

data = [i % 5000 for i in range(20_000)]
demo("dedupe_quadratic(data) == dedupe_linear(data)")
demo("round(timeit.timeit(lambda: dedupe_quadratic(data), number=1), 4)")
demo("round(timeit.timeit(lambda: dedupe_linear(data), number=1), 4)")
demo("list(dict.fromkeys([3, 1, 3, 2, 1]))")   # the one-liner (dicts keep order)

# Pairing two lists by a key: nested loop O(n*m) vs index dict O(n+m).
owners = [(f"host-{i}", f"user-{i % 50}") for i in range(3000)]
ips = [(f"host-{i}", f"10.0.{i // 256}.{i % 256}") for i in range(3000)]

def join_nested():
    return [(h, o, ip) for h, o in owners for h2, ip in ips if h == h2]

def join_indexed():
    ip_of = dict(ips)
    return [(h, o, ip_of[h]) for h, o in owners if h in ip_of]

demo("join_nested()[:1] == join_indexed()[:1]")
demo("round(timeit.timeit(join_nested, number=1), 4)")
demo("round(timeit.timeit(join_indexed, number=1), 4)")
note("Smell test: a loop whose body does `in list`, list.index, list.remove,",
     "list.insert(0), or another loop over the same data -> quadratic.")

# ===========================================================================
# 4. Generators: don't materialise what you only stream
# ===========================================================================
section("4. Generators: don't materialise what you only stream")

def squares_list(n):
    return sum([x * x for x in range(n)])      # builds a list of n ints first

def squares_gen(n):
    return sum(x * x for x in range(n))        # one int at a time

demo("squares_list(10) == squares_gen(10)")
demo("round(timeit.timeit(lambda: squares_list(200_000), number=1), 4)")
demo("round(timeit.timeit(lambda: squares_gen(200_000), number=1), 4)")
note("Time is similar; MEMORY is not: the list holds 200k ints at once.",
     "Pipelines of generators (chapter 10) keep peak memory flat for any n.")

# ===========================================================================
# 5. Early exit: stop when you know the answer
# ===========================================================================
section("5. Early exit: stop when you know the answer")

def has_bad_reading(readings):
    return any(r > 90 for r in readings)       # stops at the first True

def has_bad_reading_slow(readings):
    return len([r for r in readings if r > 90]) > 0   # checks ALL of them

readings = [95] + [40] * 200_000               # the answer is in position 0
demo("round(timeit.timeit(lambda: has_bad_reading(readings), number=10), 5)")
demo("round(timeit.timeit(lambda: has_bad_reading_slow(readings), number=10), 5)")
note("any()/all() with a generator, `return` inside a loop, `break`,",
     "and next(gen, default) are all early exits. Sort-then-break too.")

# ===========================================================================
# 6. Precomputation: do the work once, answer many times
# ===========================================================================
section("6. Precomputation: do the work once, answer many times")

temps = [40 + (i * 37) % 23 for i in range(5000)]
# "average between index i and j" asked 2000 times.
def avg_naive(i, j):
    return sum(temps[i:j]) / (j - i)           # O(j - i) per query

prefix = [0, *accumulate(temps)]               # prefix[k] = sum of temps[:k]
def avg_prefix(i, j):
    return (prefix[j] - prefix[i]) / (j - i)   # O(1) per query

queries = [(k, k + 2500) for k in range(0, 2000)]
demo("avg_naive(10, 20) == avg_prefix(10, 20)")
demo("round(timeit.timeit(lambda: [avg_naive(i, j) for i, j in queries], number=1), 4)")
demo("round(timeit.timeit(lambda: [avg_prefix(i, j) for i, j in queries], number=1), 4)")
note("Prefix sums, lookup tables, compiled regexes (re.compile), sorted",
     "copies for bisect: all 'spend O(n) once to make each query cheap'.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_dedupe_keep_order(items: list) -> list:
    """
    Return items without duplicates, first occurrence wins, in O(n).
    ex_dedupe_keep_order([3, 1, 3, 2, 1]) -> [3, 1, 2]. Items are hashable.
    The timing check runs 200_000 items and must finish in < 0.2 s.
    """
    todo()


def ex_two_sum(nums: list, target: int) -> tuple | None:
    """
    Return a pair (i, j) of indexes with i < j and nums[i] + nums[j] ==
    target, or None if there is none, in O(n) time using a dict.
    ex_two_sum([2, 7, 11, 15], 9) -> (0, 1); ex_two_sum([1, 2], 10) -> None.
    The timing check uses 100_000 numbers whose only answer is at the end.
    """
    todo()


def ex_range_sum_query(nums: list):
    """
    Precompute so that the returned function query(i, j) -> sum(nums[i:j])
    answers in O(1). q = ex_range_sum_query([1, 2, 3, 4]); q(1, 3) -> 5;
    q(0, 0) -> 0. The check runs 20_000 queries over 50_000 numbers in
    under 0.2 s total. Hint: itertools.accumulate with initial=0 (3.8+).
    """
    todo()


def ex_cached_slow_square(n: int) -> int:
    """
    Return n * n, but decorate the function with functools.cache so repeat
    calls are free. The check calls it 50_000 times with the same argument
    after making the body deliberately slow via a 2 ms sleep: without the
    cache that is 100 s; with it, < 0.5 s. Keep the sleep in the body!
    Example body:   time.sleep(0.002); return n * n
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _dedupe_timing():
    data = [i % 1000 for i in range(200_000)]
    t0 = time.perf_counter()
    out = ex_dedupe_keep_order(data)
    return out[:3], len(out), time.perf_counter() - t0 < 0.2


def _two_sum_timing():
    nums = list(range(100_000))
    t0 = time.perf_counter()
    pair = ex_two_sum(nums, 99_998 + 99_999)
    return pair, time.perf_counter() - t0 < 0.3


def _range_timing():
    nums = list(range(50_000))
    q = ex_range_sum_query(nums)
    t0 = time.perf_counter()
    total = sum(q(i, i + 1000) for i in range(0, 20_000))
    fast = time.perf_counter() - t0 < 0.2
    expected = 1000 * sum(range(20_000)) + 20_000 * sum(range(1000))   # closed form
    return q(1, 3), q(0, 0), total == expected, fast


def _cache_timing():
    t0 = time.perf_counter()
    vals = {ex_cached_slow_square(12) for _ in range(50_000)}
    return vals, time.perf_counter() - t0 < 0.5


check("dedupe_keep_order", ex_dedupe_keep_order, [3, 1, 2], [3, 1, 3, 2, 1])
check("dedupe_keep_order: 200k in < 0.2s", _dedupe_timing, ([0, 1, 2], 1000, True))
check("two_sum", ex_two_sum, (0, 1), [2, 7, 11, 15], 9)
check("two_sum: none", ex_two_sum, None, [1, 2], 10)
check("two_sum: 100k, answer at the end", _two_sum_timing, ((99_998, 99_999), True))
check("range_sum_query: 20k queries in < 0.2s", _range_timing, (3, 0, True, True))
check("cached_slow_square", _cache_timing, ({144}, True))

summary()
