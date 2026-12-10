"""
Climbing Stairs (LeetCode 70)
Pattern: 1-D dynamic programming

You are walking up a staircase with `n` steps. Each move takes you up either
1 step or 2 steps. Return how many different sequences of moves get you to the
top. The order of the moves counts, so 1 then 2 is different from 2 then 1.

Examples:
    n = 2   ->  2      (1+1, or 2)
    n = 3   ->  3      (1+1+1, 1+2, 2+1)

Constraints:
    1 <= n <= 45
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def climb_stairs(n: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("one step", solve, 1, 1)
    check("two steps", solve, 2, 2)
    check("three steps", solve, 3, 3)
    check("four steps: order of moves counts", solve, 5, 4)
    check("ten steps", solve, 89, 10)
    check_fast("largest input", solve, 1836311903, 45)


run_problem(tests, climb_stairs)
