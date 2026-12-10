"""
Swim in Rising Water (LeetCode 778)
Pattern: Advanced graphs

You get an n by n grid where each cell holds the height of the ground there, and
all heights are different. At time t the water level is t, and you may move
between two cells that touch up, down, left or right if both heights are at most
t. Moving takes no time. You start in the top left cell. Return the earliest
time at which you can reach the bottom right cell.

Examples:
    grid = [[0,2],
            [1,3]]   ->  3
    grid = [[0]]     ->  0

Constraints:
    1 <= n <= 50
    0 <= grid[r][c] < n * n, all values different
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def swim_in_water(grid: list[list[int]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(grid):
        return solve([list(row) for row in grid])

    check("example: 2 by 2", run, 3, [[0, 2], [1, 3]])
    check("one cell", run, 0, [[0]])
    check("the start is the highest cell", run, 3, [[3, 2], [0, 1]])
    check("the best route goes around", run, 4,
          [[0, 1, 2], [7, 8, 3], [6, 5, 4]])
    snake = [[0, 1, 2, 3, 4],
             [20, 21, 22, 23, 5],
             [10, 9, 8, 7, 6],
             [11, 24, 19, 18, 17],
             [12, 13, 14, 15, 16]]
    check("a winding path that turns back on itself", run, 16, snake)
    rows = [[r * 50 + c for c in range(50)] for r in range(50)]
    check_fast("50 by 50 with the answer at the highest value", run, 2499, rows)


run_problem(tests, swim_in_water)
