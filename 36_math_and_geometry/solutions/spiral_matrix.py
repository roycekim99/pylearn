"""
Spiral Matrix: worked solution

Idea: take the top row, then turn what is left a quarter turn counter-clockwise
so that the next side becomes the top row. zip(*rows) reversed does that turn.

Time: O(rows * columns * min(rows, columns)). Space: O(rows * columns).

Usual mistake: when you track four borders by hand, forgetting to check them again
before the bottom row and left column, which visits a single leftover row or
column twice.
"""


def spiral_order(matrix: list[list[int]]) -> list[int]:
    out: list[int] = []
    rows = [list(row) for row in matrix]
    while rows:
        out.extend(rows.pop(0))
        rows = [list(row) for row in zip(*rows)][::-1]
    return out
