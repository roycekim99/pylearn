"""
Data structure choices: the right container is the optimisation

Most Python speedups are not clever code; they are picking a structure
whose cheap operation matches what you do most. This lesson times the
classic pairs (list vs deque, list vs dict/set, sorted list + bisect, heapq
for top-k), shows array/memoryview for raw numbers, __slots__ for memory,
and join vs += for strings. You should know chapter 03 and chapter 14
(collections). Why it matters: O(1) vs O(n) is the difference between a
script that finishes and one you kill.
"""

import array
import bisect
import heapq
import sys
import timeit
from collections import deque

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. list vs deque: appending on the LEFT
# ===========================================================================
section("1. list vs deque: appending on the LEFT")

# list.insert(0, x) shifts every element right: O(n). deque.appendleft: O(1).
def left_list(n):
    xs = []
    for i in range(n):
        xs.insert(0, i)

def left_deque(n):
    d = deque()
    for i in range(n):
        d.appendleft(i)

demo("round(timeit.timeit(lambda: left_list(20_000), number=1), 4)")
demo("round(timeit.timeit(lambda: left_deque(20_000), number=1), 4)")
demo("list(deque([1, 2, 3], maxlen=3)) and list(deque([1, 2, 3, 4], maxlen=3))")
note("deque = double-ended queue: O(1) at both ends, O(n) in the middle.",
     "Queues, sliding windows, 'last N lines' -> deque. Random access -> list.")

# ===========================================================================
# 2. dict / set lookup vs list scan
# ===========================================================================
section("2. dict / set lookup vs list scan")

hosts_list = [f"host-{i}" for i in range(20_000)]
hosts_set = set(hosts_list)
hosts_dict = {h: i for i, h in enumerate(hosts_list)}
demo("round(timeit.timeit(lambda: 'host-19999' in hosts_list, number=200), 4)")
demo("round(timeit.timeit(lambda: 'host-19999' in hosts_set, number=200), 6)")
demo("round(timeit.timeit(lambda: hosts_list.index('host-19999'), number=200), 4)")
demo("round(timeit.timeit(lambda: hosts_dict['host-19999'], number=200), 6)")
note("'index of x' in a list is a scan; a dict value->position is a hash.",
     "If you look something up more than once, build the dict/set first.")

# ===========================================================================
# 3. Set operations replace nested loops
# ===========================================================================
section("3. Set operations replace nested loops")

up_yesterday = {"storage-01", "gateway-01", "build-01", "app-01"}
up_today = {"storage-01", "build-01", "app-01", "pi-zero"}
demo("up_yesterday - up_today")                 # went down
demo("up_today - up_yesterday")                 # came up
demo("up_yesterday & up_today")                 # stable
demo("up_yesterday ^ up_today")                 # changed either way
demo("{'storage-01', 'build-01'} <= up_today")              # subset test
note("Each of these is O(len) with C loops; the same with two Python for",
     "loops over lists is O(n*m) and 50-100x slower.")

# ===========================================================================
# 4. bisect: keep a list sorted, search in O(log n)
# ===========================================================================
section("4. bisect: keep a list sorted, search in O(log n)")

temps = []
for t in (61.5, 48.0, 72.2, 55.1, 66.6):
    bisect.insort(temps, t)                     # insert keeping order
demo("temps")
demo("bisect.bisect_left(temps, 60.0)")         # index where 60.0 would go
demo("temps[bisect.bisect_left(temps, 60.0):]") # everything >= 60.0
# Grade lookup with a breakpoints table is the classic bisect idiom:
def grade(score, breaks=(60, 70, 80, 90), letters="FDCBA"):
    return letters[bisect.bisect(breaks, score)]
demo("[grade(s) for s in (45, 60, 79, 90, 100)]")
note("insort is O(n) because of the shift; bisect search is O(log n).",
     "Many lookups, few inserts -> sorted list + bisect beats a dict when",
     "you need ranges ('everything between 50 and 60').")

# ===========================================================================
# 5. heapq for top-k
# ===========================================================================
section("5. heapq for top-k")

readings = [(i * 7919) % 100_003 for i in range(50_000)]   # 50k distinct values
demo("heapq.nlargest(3, readings)")
demo("sorted(readings, reverse=True)[:3]")
demo("round(timeit.timeit(lambda: heapq.nlargest(3, readings), number=5), 4)")
demo("round(timeit.timeit(lambda: sorted(readings)[-3:], number=5), 4)")
demo("heapq.nsmallest(2, readings, key=lambda r: -r)")
note("Top-k of n: heap is O(n log k), full sort is O(n log n). For k=3 of",
     "50k the heap wins; for k close to n just sort. Also: heappush/heappop",
     "give you a priority queue (schedulers, Dijkstra, merging streams).")

# ===========================================================================
# 6. array and memoryview: raw numbers without objects
# ===========================================================================
section("6. array and memoryview: raw numbers without objects")

py_list = list(range(100_000))
arr = array.array("i", py_list)                  # 'i' = C int, 4 bytes each
demo("sys.getsizeof(py_list)")                   # pointers only; ints live elsewhere
demo("sys.getsizeof(arr)")                       # the actual numbers
demo("arr[:3], arr.itemsize")
# memoryview slices bytes-like objects WITHOUT copying.
blob = bytes(range(256)) * 1000
mv = memoryview(blob)
demo("mv[1000:1003].tolist()")
demo("round(timeit.timeit(lambda: blob[1:], number=200), 4)")     # copies 256 KB each time
demo("round(timeit.timeit(lambda: mv[1:], number=200), 4)")       # no copy
note("array stores C values, so math on it still happens in Python one",
     "item at a time. For real numeric speed that is numpy's job (lesson 06).")

# ===========================================================================
# 7. __slots__: smaller, slightly faster instances
# ===========================================================================
section("7. __slots__: smaller, slightly faster instances")


class PointDict:
    def __init__(self, x, y):
        self.x, self.y = x, y


class PointSlots:
    __slots__ = ("x", "y")                       # no per-instance __dict__

    def __init__(self, x, y):
        self.x, self.y = x, y


pd, ps = PointDict(1, 2), PointSlots(1, 2)
demo("sys.getsizeof(pd) + sys.getsizeof(pd.__dict__)")
demo("sys.getsizeof(ps)")
demo("hasattr(ps, '__dict__')")
demo("setattr(ps, 'z', 3)")                      # no dict -> can't add attrs
note("Use __slots__ for classes you create millions of (points, tokens,",
     "cells). dataclass(slots=True) does it for you (3.10+).")

# ===========================================================================
# 8. String building: join vs +=
# ===========================================================================
section("8. String building: join vs +=")

def build_plus(n):
    s = ""
    for i in range(n):
        s += f"{i},"
    return s

def build_join(n):
    return ",".join(str(i) for i in range(n)) + ","

class Buffer:                                    # += on an ATTRIBUTE
    def build(self, n):
        self.s = ""
        for i in range(n):
            self.s += f"{i},"
        return self.s

demo("build_plus(5) == build_join(5) == Buffer().build(5)")
demo("round(timeit.timeit(lambda: build_plus(20_000), number=3), 4)")
demo("round(timeit.timeit(lambda: build_join(20_000), number=3), 4)")
demo("round(timeit.timeit(lambda: Buffer().build(20_000), number=3), 4)")
note("Surprise: += on a LOCAL str is nearly as fast as join. CPython",
     "special-cases it (it resizes in place when the refcount is 1). That",
     "trick does not apply to attributes, list items, or other interpreters,",
     "and the attribute version is quadratic. Use join; it is always O(n).")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_recent_lines(maxlen: int):
    """
    Return an object with .add(line) and .lines() -> list of at most the
    last `maxlen` lines added, oldest first, with O(1) add. r =
    ex_recent_lines(2); r.add('a'); r.add('b'); r.add('c'); r.lines() -> ['b', 'c'].
    Hint: deque(maxlen=...).
    """
    todo()


def ex_top_k(values, k: int) -> list:
    """
    Return the k largest values in descending order WITHOUT fully sorting
    (use heapq). ex_top_k([5, 1, 9, 3], 2) -> [9, 5]. If k >= len, return
    all values sorted descending. ex_top_k([], 3) -> [].
    """
    todo()


def ex_bucket(breakpoints: list, value) -> int:
    """
    breakpoints is sorted ascending. Return how many breakpoints are <=
    value, in O(log n), i.e. the bucket index. ex_bucket([10, 20, 30], 25)
    -> 2; ex_bucket([10, 20, 30], 5) -> 0; ex_bucket([10, 20, 30], 30) -> 3.
    Hint: bisect.bisect_right.
    """
    todo()


def ex_make_slotted_point():
    """
    Return a class Point with __slots__ ('x', 'y') and an __init__(x, y).
    Instances must have no __dict__ and reject p.z = 1 with AttributeError.
    """
    todo()


def ex_fast_dedupe_count(a: list, b: list) -> int:
    """
    Return how many DISTINCT values appear in both a and b, in O(len(a) +
    len(b)) time. ex_fast_dedupe_count([1, 2, 2, 3], [2, 3, 3, 4]) -> 2.
    The check uses two 100_000-element lists and must finish in < 0.3 s;
    a nested loop or `in list` approach will not.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _recent_checks():
    r = ex_recent_lines(2)
    for line in "abc":
        r.add(line)
    return r.lines()


def _slot_checks():
    P = ex_make_slotted_point()
    p = P(1, 2)
    try:
        p.z = 1
        rejected = False
    except AttributeError:
        rejected = True
    return p.x + p.y, hasattr(p, "__dict__"), rejected


def _dedupe_timing():
    import time
    a = [i % 50_000 for i in range(100_000)]
    b = [i % 70_000 + 25_000 for i in range(100_000)]
    t0 = time.perf_counter()
    n = ex_fast_dedupe_count(a, b)
    return n, time.perf_counter() - t0 < 0.3


check("recent_lines", _recent_checks, ["b", "c"])
check("top_k", ex_top_k, [9, 5], [5, 1, 9, 3], 2)
check("top_k: k too big", ex_top_k, [3, 1], [1, 3], 5)
check("top_k: empty", ex_top_k, [], [], 3)
check("bucket middle", ex_bucket, 2, [10, 20, 30], 25)
check("bucket below", ex_bucket, 0, [10, 20, 30], 5)
check("bucket on boundary", ex_bucket, 3, [10, 20, 30], 30)
check("slotted point", _slot_checks, (3, False, True))
check("fast_dedupe_count", ex_fast_dedupe_count, 2, [1, 2, 2, 3], [2, 3, 3, 4])
check("fast_dedupe_count: 100k in < 0.3s", _dedupe_timing, (25_000, True))

summary()
