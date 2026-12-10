"""
Find Median from Data Stream (LeetCode 295)
Pattern: Heap / priority queue

Numbers arrive one at a time. Build a class `MedianFinder` that can take a new
number with `add_num(num)` and, at any moment, report the median of everything
seen so far with `find_median()`. The median is the middle value of the sorted
numbers. With an even count it is the average of the two middle values.

Examples:
    add_num(4), add_num(10), find_median()   ->  7.0
    add_num(6), find_median()                ->  6

Constraints:
    -100_000 <= num <= 100_000
    find_median is only called after at least one number was added
    at most 50_000 calls in total
"""
from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class MedianFinder:
    def __init__(self) -> None:
        todo()

    def add_num(self, num: int) -> None:
        todo()

    def find_median(self) -> float:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def medians(nums):
        calls = []
        for n in nums:
            calls += [("add_num", n), ("find_median",)]
        return drive(solve, (), calls)[1::2]

    def final(nums):
        calls = [("add_num", n) for n in nums] + [("find_median",)]
        return drive(solve, (), calls)[-1]

    check("example: median between adds", medians, [4, 7, 6], [4, 10, 6])
    check("a single number", final, -3, [-3])
    check("even count gives a half", final, 1.5, [1, 2])
    check("arrival order is not sorted order", final, 3, [5, 1, 3, 2, 4])
    check("numbers arriving in falling order", medians, [9, 8.5, 8, 7.5, 7], [9, 8, 7, 6, 5])
    check("many equal values", medians, [2, 2, 2, 2, 2.0, 2], [2, 2, 2, 1, 3, 2])
    check("negative numbers", medians, [-1, -1.5, -2, -2.5], [-1, -2, -3, -4])
    check("the two extreme values", final, 0, [100_000, -100_000])

    stream = [(i * 7919) % 100_001 - 50_000 for i in range(25_000)]

    def long_stream():
        calls = []
        for n in stream:
            calls += [("add_num", n), ("find_median",)]
        return drive(solve, (), calls)[-1]

    ordered = sorted(stream)
    check_fast("50_000 calls, median asked after every add", long_stream,
               (ordered[12_499] + ordered[12_500]) / 2)


run_problem(tests, MedianFinder)
