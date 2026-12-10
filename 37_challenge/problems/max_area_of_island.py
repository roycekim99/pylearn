"""
Max Area of Island (LeetCode 695)
Pattern: Graphs

You get a grid of 0s (water) and 1s (land). An island is a group of land cells
joined up, down, left or right. Diagonal neighbours do not count. Return the
number of cells in the largest island, or 0 if there is no land.

Examples:
    grid = [[1,1,0],
            [0,1,0],
            [0,0,1]]   ->  3
    grid = [[0,0]]     ->  0

Constraints:
    rows m and columns n: 1 <= m, n <= 50
    grid[r][c] is 0 or 1
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_area_of_island(grid: list[list[int]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(rows):
        return solve([[int(ch) for ch in row] for row in rows])

    check("example: diagonal land is separate", run, 3, ["110", "010", "001"])
    check("no land", run, 0, ["000", "000"])
    check("one land cell", run, 1, ["1"])
    check("largest island is not the first one", run, 4, ["1000", "0011", "0011"])
    check("a ring around water", run, 8, ["111", "101", "111"])
    check("a U shape joins at the bottom", run, 7, ["101", "101", "111"])
    check("one row", run, 3, ["1101110"])
    check("the whole 50 by 50 grid is land", run, 2500, ["1" * 50] * 50)


run_problem(tests, max_area_of_island)
