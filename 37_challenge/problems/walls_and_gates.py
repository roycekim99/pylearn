"""
Walls and Gates (LeetCode 286)
Pattern: Graphs

A grid of rooms holds three kinds of value: -1 is a wall, 0 is a gate and
2147483647 (INF) is an empty room. For every empty room, write the number of
steps to the nearest gate, moving up, down, left or right and never through a
wall. A room with no way to a gate keeps INF. Change the grid you are given and
return nothing.

Example:
    INF  -1   0  INF          3  -1   0   1
    INF INF INF  -1    ->     2   2   1  -1
    INF  -1 INF  -1           1  -1   2  -1
      0  -1 INF INF           0  -1   3   4

Constraints:
    rows m and columns n: 1 <= m, n <= 250
    rooms[r][c] is -1, 0 or 2147483647
"""
from toolkit import check, check_fast, run_problem, todo

INF = 2147483647


# --- YOUR CODE -------------------------------------------------------------

def walls_and_gates(rooms: list[list[int]]) -> None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(rooms):
        grid = [row[:] for row in rooms]
        solve(grid)
        return grid

    check("example: two gates", run,
          [[3, -1, 0, 1], [2, 2, 1, -1], [1, -1, 2, -1], [0, -1, 3, 4]],
          [[INF, -1, 0, INF], [INF, INF, INF, -1], [INF, -1, INF, -1], [0, -1, INF, INF]])
    check("no gate leaves rooms at INF", run, [[INF, INF]], [[INF, INF]])
    check("room sealed off by walls", run, [[0, -1, INF]], [[0, -1, INF]])
    check("only a wall", run, [[-1]], [[-1]])
    check("nearest of two gates", run, [[0, 1, 2, 1, 0]], [[0, INF, INF, INF, 0]])
    check("path goes around a wall", run, [[0, -1, 6], [1, -1, 5], [2, 3, 4]],
          [[0, -1, INF], [INF, -1, INF], [INF, INF, INF]])
    size = 150
    big = [[INF] * size for _ in range(size)]
    big[0][0] = 0
    want = [[r + c for c in range(size)] for r in range(size)]
    check_fast("150 by 150 with one gate", run, want, big)


run_problem(tests, walls_and_gates)
