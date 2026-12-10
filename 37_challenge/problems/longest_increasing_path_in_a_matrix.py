"""
Longest Increasing Path in a Matrix (LeetCode 329)
Pattern: 2-D dynamic programming

You get a grid of integers. A path moves up, down, left or right between
neighbouring cells, and each cell must hold a strictly larger value than the one
before it. You may start anywhere. You cannot move diagonally or wrap around an
edge. Return the number of cells in the longest such path.

Examples:
    [[1, 2, 3],
     [8, 9, 4],
     [7, 6, 5]]      ->  9    (follow 1, 2, ... 9 around the spiral)
    [[5, 5],
     [5, 5]]         ->  1

Constraints:
    1 <= rows, columns <= 200
    0 <= matrix[r][c] <= 2**31 - 1
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def longest_increasing_path(matrix: list[list[int]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: spiral", solve, 9, [[1, 2, 3], [8, 9, 4], [7, 6, 5]])
    check("example: all equal", solve, 1, [[5, 5], [5, 5]])
    check("one cell", solve, 1, [[0]])
    check("one row, decreasing", solve, 4, [[9, 7, 4, 1]])
    check("one column with a break", solve, 3, [[1], [2], [3], [0]])
    check("no diagonal moves", solve, 2, [[1, 0], [0, 2]])
    check("no wrapping between rows", solve, 2, [[0, 0, 1], [2, 0, 0]])
    check("extreme values", solve, 2, [[0, 2**31 - 1]])
    big = [[r + c for c in range(60)] for r in range(60)]
    check_fast("60 by 60 grid, far too many paths to walk one by one", solve, 119, big)


run_problem(tests, longest_increasing_path)
