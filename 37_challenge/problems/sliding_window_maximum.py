"""
Sliding Window Maximum (LeetCode 239)
Pattern: Sliding window

You get a list of integers `nums` and a window size `k`. The window starts at
the left edge and moves right one step at a time until it reaches the end.
Return a list with the largest value inside the window at each position.

Examples:
    nums = [4, 2, 5, 1, 0], k = 3    ->  [5, 5, 5]
    nums = [9, 8, 7], k = 2          ->  [9, 8]

Constraints:
    1 <= len(nums) <= 100_000
    -10_000 <= nums[i] <= 10_000
    1 <= k <= len(nums)
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(nums, k):
        return list(solve(nums, k))

    check("example: one big value covers several windows", run, [5, 5, 5], [4, 2, 5, 1, 0], 3)
    check("example: falling values", run, [9, 8], [9, 8, 7], 2)
    check("mixed signs", run, [3, 3, 5, 5, 6, 7], [1, 3, -1, -3, 5, 3, 6, 7], 3)
    check("window of size 1", run, [2, -1, 7], [2, -1, 7], 1)
    check("window as long as the list", run, [8], [3, 8, 1, 4], 4)
    check("one element", run, [-5], [-5], 1)
    check("all negative", run, [-2, -2, -3], [-4, -2, -7, -3], 2)
    check("the maximum appears twice and one copy leaves", run, [6, 6, 6, 2], [6, 1, 6, 1, 2], 2)
    big = [10_000 - i // 5 for i in range(100_000)]
    check_fast("largest input with a wide window", run, big[:50_001], big, 50_000)


run_problem(tests, max_sliding_window)
