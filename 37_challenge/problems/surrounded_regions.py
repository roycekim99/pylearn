"""
Surrounded Regions (LeetCode 130)
Pattern: Graphs

You get a board of "X" and "O" characters. A region is a group of "O" cells
joined up, down, left or right. A region is surrounded if none of its cells is on
the edge of the board. Change every cell of every surrounded region to "X".
Change the board you are given and return nothing.

Example (rows written as strings, the board is a list of lists):
    XXXX         XXXX
    XOOX   ->    XXXX
    XXOX         XXXX
    XOXX         XOXX

Constraints:
    rows m and columns n: 1 <= m, n <= 200
    board[r][c] is "X" or "O"
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def capture_regions(board: list[list[str]]) -> None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(rows):
        board = [list(row) for row in rows]
        solve(board)
        return ["".join(row) for row in board]

    check("example: one region reaches the edge", run,
          ["XXXX", "XXXX", "XXXX", "XOXX"], ["XXXX", "XOOX", "XXOX", "XOXX"])
    check("single cell stays", run, ["O"], ["O"])
    check("one row is all edge", run, ["OXOOX"], ["OXOOX"])
    check("one cell in the middle is captured", run, ["XXX", "XXX", "XXX"], ["XXX", "XOX", "XXX"])
    check("a long winding region that reaches the edge stays", run,
          ["XXXXX", "XOOOX", "XXXOX", "XOOOX", "XOXXX"],
          ["XXXXX", "XOOOX", "XXXOX", "XOOOX", "XOXXX"])
    check("touching the edge only diagonally does not save a cell", run,
          ["OXX", "XXX", "XXX"], ["OXX", "XOX", "XXX"])
    check("all O stays", run, ["OOO", "OOO", "OOO"], ["OOO", "OOO", "OOO"])
    ring = ["X" * 200] + ["X" + "O" * 198 + "X"] * 198 + ["X" * 200]
    check_fast("200 by 200 with one huge surrounded region", run, ["X" * 200] * 200, ring)


run_problem(tests, capture_regions)
