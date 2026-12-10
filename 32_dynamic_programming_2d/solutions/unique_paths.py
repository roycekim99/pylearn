"""
Unique Paths: worked solution

Idea: you can only reach a cell from above or from the left, so its number of
paths is the sum of those two. One row of numbers is enough, updated once for
each grid row.

Time: O(m * n). Space: O(n).

Usual mistake: walking every path with recursion. The number of paths grows far too
fast for that.
"""


def unique_paths(m: int, n: int) -> int:
    row = [1] * n
    for _ in range(m - 1):
        for col in range(1, n):
            row[col] += row[col - 1]
    return row[-1]
