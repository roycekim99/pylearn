"""
Kth Largest Element in an Array (LeetCode 215)
Pattern: Heap / priority queue

Return the k-th largest value in `nums`. Think of the list sorted from big to
small and take position k, counting from 1. Repeated values each take their own
position.

Examples:
    nums = [3, 2, 1, 5, 6, 4], k = 2           ->  5
    nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4  ->  4

Constraints:
    1 <= k <= len(nums) <= 100_000
    -10_000 <= nums[i] <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_kth_largest(nums: list[int], k: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(nums, k):
        return solve(list(nums), k)

    check("example: second largest", run, 5, [3, 2, 1, 5, 6, 4], 2)
    check("example: repeats take their own positions", run, 4, [3, 2, 3, 1, 2, 4, 5, 5, 6], 4)
    check("one element", run, 7, [7], 1)
    check("k = 1 is the maximum", run, 9, [2, 9, 4], 1)
    check("k = len(nums) is the minimum", run, 2, [4, 9, 2], 3)
    check("all values equal", run, 5, [5, 5, 5, 5], 3)
    check("negative values", run, -2, [-1, -5, -2, -9], 2)
    big = [(i * 7919) % 20001 - 10000 for i in range(100_000)]
    middle = sorted(big, reverse=True)[49_999]
    check_fast("100,000 values with k in the middle", run, middle, big, 50_000)


run_problem(tests, find_kth_largest)
