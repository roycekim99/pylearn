"""
Rotting Oranges (LeetCode 994)
Pattern: Graphs

A grid holds 0 (empty), 1 (fresh orange) or 2 (rotten orange). Every minute,
each fresh orange that is directly above, below, left or right of a rotten one
turns rotten. Return the number of minutes until no fresh orange is left. If
some orange can never rot, return -1.

Examples:
    grid = [[2,1,1],
            [1,1,0],
            [0,1,1]]   ->  4
    grid = [[2,0,1]]   ->  -1

Constraints:
    rows m and columns n: 1 <= m, n <= 10
    grid[r][c] is 0, 1 or 2
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def oranges_rotting(grid: list[list[int]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(rows):
        return solve([[int(ch) for ch in row] for row in rows])

    check("example: spreads in four minutes", run, 4, ["211", "110", "011"])
    check("example: an orange cut off", run, -1, ["201"])
    check("no fresh oranges at all", run, 0, ["02"])
    check("empty grid cell only", run, 0, ["0"])
    check("fresh orange with nothing rotten", run, -1, ["1"])
    check("two rotten oranges spread at the same time", run, 2, ["211112"])
    check("rot added this minute does not spread until the next", run, 4, ["21111"])
    check("diagonal does not count", run, -1, ["20", "01"])
    snake = ["2111111111", "0000000001", "1111111111", "1000000000", "1111111111"]
    check("a long winding path", run, 31, snake)


run_problem(tests, oranges_rotting)
