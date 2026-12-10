"""
Valid Sudoku (LeetCode 36)
Pattern: Arrays and hashing

You get a 9 x 9 Sudoku board as a list of rows. Each cell is a digit "1" to "9"
or "." for an empty cell. Return True if the filled cells follow the rules: no
digit appears twice in any row, in any column, or in any of the nine 3 x 3
boxes. You do not need to solve the puzzle, and a valid board may still have no
solution.

Examples:
    a board with "5" twice in the first row          ->  False
    a half filled board with no repeats in any unit  ->  True

Constraints:
    len(board) == len(board[i]) == 9
    board[i][j] is a digit "1" to "9" or "."
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_valid_sudoku(board: list[list[str]]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def board(cells):
        grid = [["."] * 9 for _ in range(9)]
        for (r, c), digit in cells.items():
            grid[r][c] = digit
        return grid

    def run(grid):
        return solve(grid)

    solved = [[str((r * 3 + r // 3 + c) % 9 + 1) for c in range(9)] for r in range(9)]
    partial = [[solved[r][c] if (r + c) % 3 else "." for c in range(9)] for r in range(9)]

    check("example: half filled valid board", run, True, partial)
    check("a completely solved board", run, True, solved)
    check("an empty board (dots are not repeats)", run, True, board({}))
    check("repeat in a row, in different boxes", run, False, board({(0, 0): "5", (0, 8): "5"}))
    check("repeat in a column, in different boxes", run, False, board({(0, 4): "7", (8, 4): "7"}))
    check("repeat in a box only", run, False, board({(0, 0): "3", (1, 1): "3"}))
    check("repeat in the last box only", run, False, board({(6, 8): "9", (8, 6): "9"}))
    check("repeat in the middle box only", run, False, board({(3, 5): "1", (5, 3): "1"}))
    check("same digit in different rows, columns and boxes", run, True,
          board({(0, 0): "4", (1, 3): "4", (2, 6): "4", (3, 1): "4"}))


run_problem(tests, is_valid_sudoku)
