"""
Min Cost Climbing Stairs (LeetCode 746)
Pattern: 1-D dynamic programming

A staircase has a price on every step: `cost[i]` is what you pay when you step
off step i. After paying you may climb one or two steps. You may begin on step 0
or on step 1 for free. The top is one position past the last step. Return the
smallest total you must pay to reach the top.

Examples:
    cost = [10, 15, 20]          ->  15   (begin on step 1, jump two)
    cost = [1, 50, 1, 1]         ->  2    (pay steps 0 and 2)

Constraints:
    2 <= len(cost) <= 1000
    0 <= cost[i] <= 999
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def min_cost_climbing_stairs(cost: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: begin on step 1", solve, 15, [10, 15, 20])
    check("example: skip the expensive step", solve, 2, [1, 50, 1, 1])
    check("two steps, take the cheaper start", solve, 3, [7, 3])
    check("all free", solve, 0, [0, 0, 0, 0])
    check("always taking the cheaper next step is not enough", solve, 3, [0, 2, 3, 999])
    check("the last step can be skipped", solve, 1, [5, 1, 999])
    check_fast("800 steps", solve, 400 * 999, [999] * 800)


run_problem(tests, min_cost_climbing_stairs)
