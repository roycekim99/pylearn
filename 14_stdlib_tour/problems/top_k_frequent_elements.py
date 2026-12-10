"""
Top K Frequent Elements (LeetCode 347)
Pattern: Arrays and hashing

You get a list of integers `nums` and a number `k`. Return the k values that
appear most often, in any order. The input is chosen so that there is only one
correct set of k values.

Examples:
    nums = [7, 7, 7, 2, 2, 9], k = 2   ->  [7, 2]
    nums = [4], k = 1                  ->  [4]

Constraints:
    1 <= len(nums) <= 100_000
    -10_000 <= nums[i] <= 10_000
    1 <= k <= number of different values in nums
    the answer is unique
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def top(nums, k):
        return sorted(solve(nums, k))

    check("example: two most common", top, [1, 2], [1, 1, 1, 2, 2, 3], 2)
    check("example: one element", top, [1], [1], 1)
    check("most common is not the largest value", top, [1], [9, 1, 1, 1, 8], 1)
    check("negative values", top, [-3, -1], [-1, -1, -3, -3, -3, 2], 2)
    check("k equals the number of different values", top, [4, 5, 6], [6, 5, 4, 5, 6, 6], 3)
    check("a tie inside the top k", top, [2, 3], [3, 2, 3, 2, 1], 2)
    big = list(range(-10_000, 10_001)) * 4 + [7] * 10_000 + [-7] * 6_000
    check_fast("largest input", top, [-7, 7], big, 2)


run_problem(tests, top_k_frequent)
