"""
Jump Game (LeetCode 55)
Pattern: Greedy

You stand on the first position of the list `nums`. The value `nums[i]` is the
longest jump you can make from position i, and you may jump any shorter
distance too. Return True if you can reach the last position.

Examples:
    nums = [2, 3, 1, 1, 4]   ->  True
    nums = [3, 2, 1, 0, 4]   ->  False    (every route ends on the 0)

Constraints:
    1 <= len(nums) <= 10_000
    0 <= nums[i] <= 100_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def can_jump(nums: list[int]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: reachable", solve, True, [2, 3, 1, 1, 4])
    check("example: stuck on a zero", solve, False, [3, 2, 1, 0, 4])
    check("already at the end", solve, True, [0])
    check("cannot move at all", solve, False, [0, 1])
    check("jumps over zeros", solve, True, [2, 0, 0])
    check("the longest jump is not the best one", solve, True, [3, 0, 8, 0, 0, 0, 0, 0, 0])
    check("a zero just before the end", solve, False, [1, 1, 0, 1])
    check("jump longer than the list", solve, True, [100_000, 0, 0])
    stuck = list(range(9998, -1, -1)) + [0]
    check_fast("largest input, end is out of reach", solve, False, stuck)


run_problem(tests, can_jump)
