"""
Kth Largest Element in a Stream (LeetCode 703)
Pattern: Heap / priority queue

Design a class `KthLargest`. You create it with a number `k` and a starting
list of scores `nums`. Each call to `add(val)` records one more score and
returns the k-th largest score seen so far. Repeated values count separately,
so in [5, 5, 4] the second largest is 5.

Examples:
    t = KthLargest(3, [4, 5, 8, 2])
    t.add(3)   ->  4
    t.add(5)   ->  5
    t.add(10)  ->  5

Constraints:
    0 <= len(nums) <= 10_000
    1 <= k <= len(nums) + 1
    -10_000 <= nums[i], val <= 10_000
    at most 10_000 calls to add
"""
from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        todo()

    def add(self, val: int) -> int:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(k, nums, values):
        return drive(solve, (k, list(nums)), [("add", v) for v in values])

    check("example: third largest", run, [4, 5, 5, 8, 8], 3, [4, 5, 8, 2], [3, 5, 10, 9, 4])
    check("empty start with k = 1", run, [-3, -2, -2, 4], 1, [], [-3, -2, -4, 4])
    check("one element short of k at the start", run, [1, 2, 3], 2, [3], [1, 2, 3])
    check("duplicates count separately", run, [5, 5, 5], 2, [5, 5, 4], [1, 5, 6])
    check("all negative values", run, [-8, -7, -7], 2, [-10, -8], [-7, -7, -5])
    check("smallest and largest values", run, [-10000, 10000], 1, [], [-10000, 10000])

    start = [(i * 7919) % 20001 - 10000 for i in range(10_000)]
    added = [10_000] * 10_000
    check_fast("10,000 scores then 10,000 calls to add",
               lambda: run(1, start, added), [10_000] * 10_000)


run_problem(tests, KthLargest)
