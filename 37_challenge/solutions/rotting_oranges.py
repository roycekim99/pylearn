"""
Rotting Oranges: worked solution

Idea: a breadth-first search that starts from all rotten oranges at once. Each
round of the search is one minute. Count the fresh ones so you know at the end
whether any were left.

Time: O(m * n). Space: O(m * n).

Usual mistake: searching from one rotten orange at a time, or adding one extra
minute for the last round in which nothing changed.
"""


def oranges_rotting(grid: list[list[int]]) -> int:
    cells = {(r, c): v for r, row in enumerate(grid) for c, v in enumerate(row)}
    fresh = {pos for pos, v in cells.items() if v == 1}
    edge = [pos for pos, v in cells.items() if v == 2]
    minutes = 0
    while fresh and edge:
        reached = []
        for r, c in edge:
            for pos in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if pos in fresh:
                    fresh.remove(pos)
                    reached.append(pos)
        edge = reached
        minutes += bool(reached)
    return -1 if fresh else minutes
