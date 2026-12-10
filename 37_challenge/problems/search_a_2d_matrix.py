"""
Search a 2D Matrix (LeetCode 74)
Pattern: Binary search

You get a grid of integers. Each row is sorted from small to large, and the
first number of each row is bigger than the last number of the row above it.
Return True if `target` is in the grid, otherwise False. Aim for
O(log(rows * columns)) time.

Examples:
    matrix = [[1, 3], [6, 8]], target = 6   ->  True
    matrix = [[1, 3], [6, 8]], target = 4   ->  False

Constraints:
    1 <= len(matrix), len(matrix[i]) <= 100
    -10_000 <= matrix[i][j], target <= 10_000
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def search_matrix(matrix: list[list[int]], target: int) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(matrix, target):
        return solve(matrix, target)

    def every_cell(rows, cols):
        grid = [[2 * (r * cols + c) for c in range(cols)] for r in range(rows)]
        values = range(-1, 2 * rows * cols + 1)
        return all(solve(grid, v) == (v >= 0 and v % 2 == 0 and v < 2 * rows * cols)
                   for v in values)

    check("example: first of a row", run, True, [[1, 3], [6, 8]], 6)
    check("example: falls between rows", run, False, [[1, 3], [6, 8]], 4)
    check("one cell, found", run, True, [[5]], 5)
    check("one cell, not found", run, False, [[5]], -5)
    check("one row", run, True, [[1, 4, 7, 9]], 9)
    check("one column", run, True, [[1], [4], [7]], 4)
    check("below the smallest and above the largest", lambda: [
        solve([[1, 2], [3, 4]], 0), solve([[1, 2], [3, 4]], 5)], [False, False])
    check("every value and gap in a 3 x 5 grid", every_cell, True, 3, 5)
    check("every value and gap in a 5 x 3 grid", every_cell, True, 5, 3)
    check("values at the limits", run, True, [[-10_000, 0], [1, 10_000]], 10_000)


run_problem(tests, search_matrix)
