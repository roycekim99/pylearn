"""
Word Search (LeetCode 79)
Pattern: Backtracking

You get a grid of letters `board` and a string `word`. Return True if you can
spell `word` by walking the grid: start on any cell, then keep stepping up,
down, left or right. One cell can be used only once in a single walk.

Examples:
    board rows "ABCE", "SFCS", "ADEE", word "SEE"   ->  True
    the same board, word "ABCB"                     ->  False

Constraints:
    1 <= rows, columns <= 6
    1 <= len(word) <= 15
    board and word hold only upper and lower case English letters
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def exist(board: list[list[str]], word: str) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def find(rows, word):
        return solve([list(r) for r in rows], word)

    grid = ["ABCE", "SFCS", "ADEE"]
    check("example: a path that turns", find, True, grid, "ABCCED")
    check("example: short word in the corner", find, True, grid, "SEE")
    check("a cell cannot be used twice", find, False, grid, "ABCB")
    check("one cell, matching letter", find, True, ["a"], "a")
    check("one cell, word needs it twice", find, False, ["a"], "aa")
    check("no diagonal steps", find, False, ["AB", "CD"], "AD")
    check("rows do not wrap around", find, False, ["AB", "CD"], "BC")
    check("upper and lower case differ", find, False, ["ab"], "AB")
    check("cells from a dead end are free again", find, True,
          ["ABCE", "SFES", "ADEE"], "ABCESEEEFS")
    check("the path uses every cell", find, True, ["ABC", "FED"], "ABCDEF")
    check("the first starting cell fails, a later one works", find, True, ["AXAB"], "AB")


run_problem(tests, exist)
