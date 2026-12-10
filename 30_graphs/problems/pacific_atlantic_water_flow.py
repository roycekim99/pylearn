"""
Pacific Atlantic Water Flow (LeetCode 417)
Pattern: Graphs

An island is a grid `heights`, one number per cell. The Pacific touches the top
and left edges, the Atlantic touches the bottom and right edges. Rain water can
move up, down, left or right to a cell that is the same height or lower, and
from an edge cell into the ocean on that edge. Return the [row, column] of
every cell whose water can reach both oceans, in any order.

Examples:
    rows [1, 2], [4, 3]   ->  [[0, 1], [1, 0], [1, 1]]
    rows [7]              ->  [[0, 0]]

Constraints:
    1 <= rows, columns <= 200
    0 <= heights[r][c] <= 100_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def cells(heights):
        return sorted(list(cell) for cell in solve([row.copy() for row in heights]))

    def every(rows, cols):
        return [[r, c] for r in range(rows) for c in range(cols)]

    island = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1],
              [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    check("example: five by five", cells,
          [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]], island)
    check("a single cell", cells, [[0, 0]], [[0]])
    check("a single row touches both oceans everywhere", cells, every(1, 4), [[4, 1, 9, 2]])
    check("a single column", cells, every(3, 1), [[1], [100_000], [0]])
    check("flat ground", cells, every(3, 4), [[5] * 4 for _ in range(3)])
    check("a pit in the middle holds its water", cells,
          [c for c in every(3, 3) if c != [1, 1]], [[5, 5, 5], [5, 1, 5], [5, 5, 5]])
    check("water flows right, down and then back left", cells,
          [[0, 0], [0, 1], [0, 2], [0, 3], [0, 4], [1, 0], [1, 1], [1, 2], [1, 3], [1, 4],
           [2, 0], [2, 1], [2, 2], [2, 3], [2, 4], [3, 0], [3, 1], [3, 2], [3, 3], [3, 4]],
          [[9, 9, 9, 9, 9], [9, 5, 4, 3, 9], [9, 9, 9, 2, 9], [0, 0, 1, 2, 9]])
    check("low corners that only one ocean can use", cells, [[0, 2], [1, 1], [2, 0]],
          [[1, 2, 3], [2, 3, 2], [3, 2, 1]])

    check_fast("90 by 90 flat ground", cells, every(90, 90), [[1] * 90 for _ in range(90)])


run_problem(tests, pacific_atlantic)
