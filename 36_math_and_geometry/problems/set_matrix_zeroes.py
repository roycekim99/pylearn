"""
Set Matrix Zeroes (LeetCode 73)
Pattern: Math and geometry

For every cell of `matrix` that holds 0, set its whole row and its whole column
to 0. Only the zeros that were there at the start count. Change the grid you
were given. Your function does not need to return anything. As a harder goal,
use only a constant amount of extra memory.

Examples:
    [[1, 1, 1],              [[1, 0, 1],
     [1, 0, 1],    becomes    [0, 0, 0],
     [1, 1, 1]]               [1, 0, 1]]

Constraints:
    1 <= rows, columns <= 200
    -2**31 <= matrix[i][j] <= 2**31 - 1
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def set_zeroes(matrix: list[list[int]]) -> None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    def zeroed(matrix):
        solve(matrix)
        return matrix

    check("example: zero in the centre", zeroed, [[1, 0, 1], [0, 0, 0], [1, 0, 1]],
          [[1, 1, 1], [1, 0, 1], [1, 1, 1]])
    check("example: two zeros in the top row", zeroed,
          [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]],
          [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]])
    check("no zeros", zeroed, [[1, 2], [3, 4]], [[1, 2], [3, 4]])
    check("a single zero cell", zeroed, [[0]], [[0]])
    check("a single row", zeroed, [[0, 0, 0]], [[1, 0, 3]])
    check("zero in the top row only", zeroed, [[0, 0, 0], [4, 0, 6], [7, 0, 9]],
          [[1, 0, 3], [4, 5, 6], [7, 8, 9]])
    check("zero in the left column only", zeroed, [[0, 2, 3], [0, 0, 0], [0, 8, 9]],
          [[1, 2, 3], [0, 5, 6], [7, 8, 9]])
    check("zeros in the top row and the left column", zeroed,
          [[0, 0, 0], [0, 0, 6], [0, 0, 0]], [[1, 0, 3], [4, 5, 6], [0, 8, 9]])
    check("extreme and negative values", zeroed, [[0, 0], [0, -2**31]],
          [[0, -1], [2**31 - 1, -2**31]])


run_problem(tests, set_zeroes)
