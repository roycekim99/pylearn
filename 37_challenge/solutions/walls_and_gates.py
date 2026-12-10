"""
Walls and Gates: worked solution

Idea: start a breadth-first search from all the gates at once. The first time
the search reaches a room is along a shortest path from the nearest gate.

Time: O(m * n). Space: O(m * n).

Usual mistake: running a separate search from every empty room. Search from the
gates outward and each room is filled once.
"""
from collections import deque

INF = 2147483647


def walls_and_gates(rooms: list[list[int]]) -> None:
    rows, cols = len(rooms), len(rooms[0])
    queue = deque((r, c) for r in range(rows) for c in range(cols) if rooms[r][c] == 0)
    while queue:
        r, c = queue.popleft()
        for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= y < rows and 0 <= x < cols and rooms[y][x] == INF:
                rooms[y][x] = rooms[r][c] + 1
                queue.append((y, x))
