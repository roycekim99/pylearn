"""
Valid Sudoku: worked solution

Idea: visit each filled cell once and remember what you saw. Store three kinds
of tuples in one set: (row, digit), (column, digit) and (box, digit). The box
of a cell is the pair (r // 3, c // 3). If any tuple is already there, the
board breaks a rule.

Time: O(81), which is constant. Space: O(81).

Usual mistake: checking rows and columns and forgetting the boxes, or counting
"." as a digit.
"""


def is_valid_sudoku(board: list[list[str]]) -> bool:
    seen = set()
    for r, row in enumerate(board):
        for c, digit in enumerate(row):
            if digit == ".":
                continue
            keys = (("row", r, digit), ("col", c, digit), ("box", r // 3, c // 3, digit))
            if any(key in seen for key in keys):
                return False
            seen.update(keys)
    return True
