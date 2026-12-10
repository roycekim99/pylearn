"""
Swim in Rising Water: worked solution

Idea: the time for a route is its highest cell, and you want the route where
that is lowest. Dijkstra's method with a heap does it: always expand the lowest
cell on the border of what you have reached, and track the highest one taken.

Time: O(n^2 log n). Space: O(n^2).

Usual mistake: adding the heights along the route, or only moving right and
down.
"""
import heapq


def swim_in_water(grid: list[list[int]]) -> int:
    n = len(grid)
    heap, seen, level = [(grid[0][0], 0, 0)], {(0, 0)}, 0
    while heap:
        height, r, c = heapq.heappop(heap)
        level = max(level, height)
        if r == c == n - 1:
            break
        for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= y < n and 0 <= x < n and (y, x) not in seen:
                seen.add((y, x))
                heapq.heappush(heap, (grid[y][x], y, x))
    return level
