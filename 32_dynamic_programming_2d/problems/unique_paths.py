"""
Unique Paths (LeetCode 62)
Pattern: 2-D dynamic programming

A robot stands in the top left cell of a grid with `m` rows and `n` columns.
Each move takes it one cell to the right or one cell down, and it never goes
back. Return how many different routes lead to the bottom right cell.

Examples:
    m = 3, n = 2   ->  3     (right-down-down, down-right-down, down-down-right)
    m = 3, n = 7   ->  28

Constraints:
    1 <= m, n <= 100
    the answer is at most 2 * 10**9
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def unique_paths(m: int, n: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: three rows, two columns", solve, 3, 3, 2)
    check("example: three rows, seven columns", solve, 28, 3, 7)
    check("rows and columns swapped", solve, 28, 7, 3)
    check("a single cell", solve, 1, 1, 1)
    check("one long row", solve, 1, 1, 100)
    check("one long column", solve, 1, 100, 1)
    check("square grid", solve, 48620, 10, 10)
    check_fast("over a billion paths", solve, 1166803110, 17, 18)


run_problem(tests, unique_paths)
