"""
Number of Islands (LeetCode 200)
Pattern: Graphs

You get a map as a grid of the strings "1" (land) and "0" (water). An island is
a group of land cells connected up, down, left or right. Everything outside the
grid is water. Return how many islands there are.

Examples:
    rows "110", "100", "001"   ->  2
    rows "000"                 ->  0

Constraints:
    1 <= rows, columns <= 300
    grid[r][c] is "0" or "1"
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def num_islands(grid: list[list[str]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def count(rows):
        return solve([list(r) for r in rows])

    check("example: one large island", count, 1, ["11110", "11010", "11000", "00000"])
    check("example: three islands", count, 3, ["11000", "11000", "00100", "00011"])
    check("all water", count, 0, ["000", "000"])
    check("a single land cell", count, 1, ["1"])
    check("touching corners do not connect", count, 5, ["101", "010", "101"])
    check("two arms that join at the bottom", count, 1, ["101", "101", "111"])
    check("a path that winds up and left", count, 1,
          ["11111", "00001", "11101", "10001", "11111"])
    check("an island inside a lake", count, 2, ["11111", "10001", "10101", "10001", "11111"])
    check("one row", count, 3, ["1101011"])
    check("the largest grid, all land (deep recursion breaks here)", count, 1,
          ["1" * 300] * 300)


run_problem(tests, num_islands)
