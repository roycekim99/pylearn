"""
N-Queens (LeetCode 51)
Pattern: Backtracking

Place `n` queens on an n by n chessboard so that no two share a row, a column or
a diagonal. Return every possible placement. A placement is a list of n strings,
one per row, with "Q" for a queen and "." for an empty square. Any order of
placements is accepted.

Examples:
    n = 4  ->  [[".Q..","...Q","Q...","..Q."], ["..Q.","Q...","...Q",".Q.."]]
    n = 1  ->  [["Q"]]

Constraints:
    1 <= n <= 9
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def solve_n_queens(n: int) -> list[list[str]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(n):
        return sorted(list(b) for b in solve(n))

    def valid(n, count):
        def ok(boards):
            if len(boards) != count or len({tuple(b) for b in boards}) != count:
                return False
            for board in boards:
                if len(board) != n or any(sorted(r) != ["."] * (n - 1) + ["Q"] for r in board):
                    return False
                cols = [r.index("Q") for r in board]
                if any(len({c + k * r for r, c in enumerate(cols)}) != n for k in (-1, 0, 1)):
                    return False
            return True
        return ok

    check("n = 1", run, [["Q"]], 1)
    check("n = 2 has no placement", run, [], 2)
    check("n = 3 has no placement", run, [], 3)
    check("example: n = 4", run,
          [["..Q.", "Q...", "...Q", ".Q.."], [".Q..", "...Q", "Q...", "..Q."]], 4)
    check("n = 5 has 10 valid placements", run, valid(5, 10), 5)
    check("n = 6 has 4, diagonals far apart count", run, valid(6, 4), 6)
    check("n = 9 has 352 valid placements", run, valid(9, 352), 9)


run_problem(tests, solve_n_queens)
