"""
Rotate Image: worked solution

Idea: a clockwise quarter turn is the same as reversing the order of the rows
and then swapping each cell with its mirror across the main diagonal.

Time: O(n^2). Space: O(1).

Usual mistake: writing matrix = [...] inside the function. That points your local name
at a new grid and leaves the caller's grid unchanged. Also, swapping every cell
across the diagonal does each swap twice and undoes it.
"""


def rotate(matrix: list[list[int]]) -> None:
    matrix.reverse()
    for r in range(len(matrix)):
        for c in range(r):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
