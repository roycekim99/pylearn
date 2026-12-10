"""
Spiral Matrix (LeetCode 54)
Pattern: Math and geometry

Return all numbers of the grid `matrix` in spiral order: start at the top left,
go right along the top, down the right side, left along the bottom, up the left
side, and continue inward until every cell has been visited once.

Examples:
    [[1, 2, 3],
     [4, 5, 6],     ->  [1, 2, 3, 6, 9, 8, 7, 4, 5]
     [7, 8, 9]]

Constraints:
    1 <= rows, columns <= 10
    -100 <= matrix[i][j] <= 100
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def spiral_order(matrix: list[list[int]]) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: three by three", solve, [1, 2, 3, 6, 9, 8, 7, 4, 5],
          [[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    check("example: wider than tall", solve, [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7],
          [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
    check("taller than wide", solve, [1, 2, 4, 6, 8, 7, 5, 3],
          [[1, 2], [3, 4], [5, 6], [7, 8]])
    check("a single cell", solve, [-100], [[-100]])
    check("a single row", solve, [1, 2, 3], [[1, 2, 3]])
    check("a single column", solve, [1, 2, 3], [[1], [2], [3]])
    check("repeated values", solve, [0] * 12, [[0] * 4 for _ in range(3)])
    check("one inner row left over", solve, [1, 2, 3, 4, 5, 10, 15, 14, 13, 12, 11, 6, 7, 8, 9],
          [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]])
    check("one inner column left over", solve, [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8],
          [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])


run_problem(tests, spiral_order)
