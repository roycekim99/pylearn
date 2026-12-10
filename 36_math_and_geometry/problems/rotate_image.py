"""
Rotate Image (LeetCode 48)
Pattern: Math and geometry

`matrix` is an n by n grid of numbers. Turn it a quarter turn clockwise. Change
the grid you were given, without building a second grid. Your function does not
need to return anything.

Examples:
    [[1, 2],      becomes   [[3, 1],
     [3, 4]]                 [4, 2]]

    [[1, 2, 3],   becomes   [[7, 4, 1],
     [4, 5, 6],              [8, 5, 2],
     [7, 8, 9]]              [9, 6, 3]]

Constraints:
    1 <= n <= 20
    -1000 <= matrix[i][j] <= 1000
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def rotate(matrix: list[list[int]]) -> None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    def rotated(matrix):
        solve(matrix)
        return matrix

    check("a single cell", rotated, [[1]], [[1]])
    check("two by two", rotated, [[3, 1], [4, 2]], [[1, 2], [3, 4]])
    check("example: three by three", rotated, [[7, 4, 1], [8, 5, 2], [9, 6, 3]],
          [[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    check("four by four has two rings", rotated,
          [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]],
          [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]])
    check("negative and repeated values", rotated, [[0, -1000], [1000, -1000]],
          [[-1000, -1000], [0, 1000]])
    big = [[r * 20 + c for c in range(20)] for r in range(20)]
    turned = [[(19 - c) * 20 + r for c in range(20)] for r in range(20)]
    check("largest grid", rotated, turned, big)


run_problem(tests, rotate)
