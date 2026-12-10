"""
Set Matrix Zeroes: worked solution

Idea: use the first row and first column as notes about which rows and columns
need clearing. First remember whether they held a zero themselves, because the
notes overwrite them.

Time: O(rows * columns). Space: O(1).

Usual mistake: clearing rows and columns as soon as you see a zero. The new zeros are
then read as original ones and the whole grid empties.
"""


def set_zeroes(matrix: list[list[int]]) -> None:
    rows, cols = len(matrix), len(matrix[0])
    first_row = 0 in matrix[0]
    first_col = any(row[0] == 0 for row in matrix)
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = matrix[0][c] = 0
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    if first_row:
        matrix[0] = [0] * cols
    if first_col:
        for row in matrix:
            row[0] = 0
