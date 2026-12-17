"""
Measure first: timeit, perf_counter and Big-O intuition

Before you optimise anything, get a number. This lesson shows the two
stdlib timers you should use, the mistakes people make with them (timing
once, including setup, using time.time), the difference between micro and
macro benchmarks, and a tiny experiment that makes Big-O concrete. You
should know chapter 03 (lists, sets) and chapter 04 (functions). Why it
matters: most "optimisations" shipped without a measurement make code
uglier and no faster.
"""

import time
import timeit

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. timeit: the right tool for small snippets
# ===========================================================================
section("1. timeit: the right tool for small snippets")

# timeit runs a statement many times in a clean namespace, disables the
# garbage collector while timing, and returns TOTAL seconds for `number` runs.
demo("round(timeit.timeit('sum(range(1000))', number=2000), 4)")
# Pass setup code separately so it is not timed. Or pass callables.
demo("round(timeit.timeit('x in s', setup='s = set(range(10_000)); x = 9_999', number=100_000), 4)")
demo("round(timeit.timeit(lambda: sorted([3, 1, 2]), number=100_000), 4)")
# globals= lets the snippet see your own objects (like demo() does).
playlist = ["Idioteque", "Reckoner", "Nude", "Videotape"]
demo("round(timeit.timeit('playlist.index(\"Nude\")', globals=globals(), number=100_000), 4)")
note("From a shell: python3 -m timeit -s 'xs = list(range(1000))' 'sum(xs)'",
     "It picks `number` for you and prints per-loop time. No magic needed.")

# ===========================================================================
# 2. Repeat and take the MIN, not the mean
# ===========================================================================
section("2. Repeat and take the MIN, not the mean")

# One measurement includes whatever else your machine was doing (a browser
# tab, a cron job). The minimum of several repeats is closest to the true
# cost; the mean is polluted by noise, which is only ever positive.
runs = timeit.repeat("sum(range(2000))", number=500, repeat=5)
demo("[round(r, 4) for r in runs]")
demo("round(min(runs), 4) <= round(sum(runs) / len(runs), 4)")
note("Report min for 'how fast CAN this be', but look at the spread too:",
     "a huge spread means your benchmark is dominated by noise.")

# ===========================================================================
# 3. time.perf_counter for anything bigger
# ===========================================================================
section("3. time.perf_counter for anything bigger")

# time.time() is wall-clock and can jump (NTP). perf_counter is monotonic
# and high resolution. Use it for sections of real code, not one-liners.
def load_and_parse(n):
    rows = [f"host-{i},{i % 7},{i * 3}" for i in range(n)]
    return [tuple(r.split(",")) for r in rows]

t0 = time.perf_counter()
rows = load_and_parse(20_000)
elapsed = time.perf_counter() - t0
demo("len(rows)")
demo("elapsed < 0.5")
demo("time.perf_counter_ns() > 0")          # integer nanoseconds, no float rounding
demo("time.get_clock_info('perf_counter').monotonic")
note("Pattern: t0 = perf_counter(); ...work...; dt = perf_counter() - t0.",
     "Chapter 12 showed how to wrap that in a context manager or decorator.")

# ===========================================================================
# 4. Micro vs macro benchmarks
# ===========================================================================
section("4. Micro vs macro benchmarks")

note("MICRO: 'is a list comp faster than map()?' -> timeit, millions of runs,",
     "  tells you about one expression in isolation.",
     "MACRO: 'how long does the nightly report take?' -> perf_counter around",
     "  the real workload with real data sizes.",
     "A micro win of 30 ns per call is invisible if the macro cost is 2 s",
     "of disk I/O. Measure at the level where the user feels it.")

# Example: both are 'fast', but only one matters once there's I/O involved.
def parse_fast(line):
    return line.split(",")

def parse_slow(line):
    return [p for p in line.split(",")]

line = "storage-01,10.20.1.5,up"
demo("round(timeit.timeit(lambda: parse_fast(line), number=50_000), 4)")
demo("round(timeit.timeit(lambda: parse_slow(line), number=50_000), 4)")

# ===========================================================================
# 5. Big-O you can feel: list vs set membership
# ===========================================================================
section("5. Big-O you can feel: list vs set membership")

# `x in list` scans every element: O(n). `x in set` hashes x: O(1).
# Watch how the list time grows with n while the set time stays flat.
print(f"  {'n':>8} {'list (ms)':>10} {'set (ms)':>10}")
for n in (1_000, 10_000, 100_000):
    data_list = list(range(n))
    data_set = set(data_list)
    missing = -1                                       # worst case: scan everything
    t_list = timeit.timeit(lambda: missing in data_list, number=200)
    t_set = timeit.timeit(lambda: missing in data_set, number=200)
    print(f"  {n:>8} {t_list * 1000:>10.3f} {t_set * 1000:>10.3f}")
note("10x more data -> ~10x more list time, same set time. That is the",
     "whole of Big-O: how cost GROWS with n, not how big it is at one n.",
     "Converting a list you search repeatedly into a set is the single",
     "most common 100x speedup in everyday Python.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_best_of(fn, repeat: int = 5) -> float:
    """
    Call fn() `repeat` times, timing each call with time.perf_counter, and
    return the MINIMUM duration in seconds (a float > 0).
    ex_best_of(lambda: sum(range(100))) -> something like 1e-6.
    """
    todo()


def ex_fastest(candidates: dict, number: int = 2000) -> str:
    """
    candidates maps a name -> zero-argument callable. Time each one with
    timeit.timeit(fn, number=number) and return the NAME of the fastest.
    ex_fastest({'sleepy': lambda: sum(range(5000)), 'quick': lambda: 1}) -> 'quick'.
    """
    todo()


def ex_fast_lookup(haystack: list):
    """
    Return a one-argument callable `contains(x) -> bool` that answers
    membership in `haystack` in O(1) time. The check builds a 200_000-item
    haystack and calls contains() 20_000 times with misses; the whole thing
    must finish in under 0.5 s (a list scan would take many seconds).
    Hint: precompute once, outside the returned function.
    """
    todo()


def ex_growth_ratio(fn, small: int, big: int) -> float:
    """
    Time fn(small) and fn(big) once each with perf_counter and return
    time(big) / time(small). The check uses a linear function with
    big = 50 * small and accepts any ratio between 5 and 500 (timing is
    noisy; the point is that it grows). Hint: run fn once untimed first
    so caches and imports are warm.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _fast_lookup_checks():
    hay = list(range(200_000))
    contains = ex_fast_lookup(hay)
    t0 = time.perf_counter()
    hits = sum(contains(-i) for i in range(1, 20_001)) + contains(5)
    return hits, time.perf_counter() - t0 < 0.5


check("best_of returns a small positive float", ex_best_of,
      lambda r: isinstance(r, float) and 0 < r < 0.05, lambda: sum(range(100)))
check("fastest", ex_fastest, "quick",
      {"sleepy": lambda: sum(range(5000)), "quick": lambda: 1})
check("fast_lookup is O(1)", _fast_lookup_checks, (1, True))
check("growth_ratio is roughly linear", ex_growth_ratio,
      lambda r: 5 <= r <= 500, lambda n: sum(range(n)), 20_000, 1_000_000)

summary()
