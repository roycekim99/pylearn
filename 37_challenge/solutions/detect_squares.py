"""
Detect Squares: worked solution

Idea: keep a count for each point, grouped by column. A second point in the
query's column fixes the side length. The square then lies to the left or to the
right, so multiply the counts of the three stored corners.

Time: add O(1), count O(points in one column). Space: O(distinct points).

Usual mistake: trying all triples of points, or forgetting to multiply by how often each
corner was added.
"""

from collections import Counter, defaultdict


class DetectSquares:
    def __init__(self):
        self.columns: defaultdict[int, Counter] = defaultdict(Counter)

    def add(self, point: list[int]) -> None:
        x, y = point
        self.columns[x][y] += 1

    def count(self, point: list[int]) -> int:
        qx, qy = point
        column = self.columns.get(qx, Counter())
        total = 0
        for y, copies in column.items():
            side = y - qy
            if side == 0:
                continue
            for x in (qx - side, qx + side):
                other = self.columns.get(x, Counter())
                total += copies * other[qy] * other[y]
        return total
