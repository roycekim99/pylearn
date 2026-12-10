"""
Min Cost to Connect All Points: worked solution

Idea: this is a minimum spanning tree. Prim's method grows one connected group.
For every point outside it, remember the cheapest link into the group, add the
cheapest of those points, and update the rest.

Time: O(n^2). Space: O(n).

Usual mistake: linking each point to its own nearest neighbour, which can leave
separate clusters that are never joined.
"""


def min_cost_connect_points(points: list[list[int]]) -> int:
    best = {(x, y): float("inf") for x, y in points}
    best[tuple(points[0])] = 0
    total = 0
    while best:
        x, y = min(best, key=best.__getitem__)
        total += best.pop((x, y))
        for (a, b), cost in best.items():
            d = abs(a - x) + abs(b - y)
            if d < cost:
                best[a, b] = d
    return total
