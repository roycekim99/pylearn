"""
Longest Increasing Path in a Matrix: worked solution

Idea: work through the grid in layers. First take every cell with no smaller neighbour.
Remove them, then take the cells that now have none left, and so on. The number
of layers is the length of the longest path.

Time: O(rows * cols). Space: O(rows * cols).

Usual mistake: running a fresh search from every cell without remembering results. A cache
on a recursive search fixes that, but a very long path can then hit Python's
recursion limit.
"""


def longest_increasing_path(matrix: list[list[int]]) -> int:
    rows, cols = len(matrix), len(matrix[0])

    def neighbours(r, c):
        for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= y < rows and 0 <= x < cols:
                yield y, x

    waiting = {(r, c): sum(matrix[y][x] < matrix[r][c] for y, x in neighbours(r, c))
               for r in range(rows) for c in range(cols)}
    layer = [cell for cell, count in waiting.items() if count == 0]
    length = 0
    while layer:
        length += 1
        following = []
        for r, c in layer:
            for y, x in neighbours(r, c):
                if matrix[y][x] > matrix[r][c]:
                    waiting[y, x] -= 1
                    if waiting[y, x] == 0:
                        following.append((y, x))
        layer = following
    return length
