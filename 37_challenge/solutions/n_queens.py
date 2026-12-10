"""
N-Queens: worked solution

Idea: put one queen in each row, top to bottom. Keep sets of the columns and
both diagonal directions already taken: row + col is the same along one kind,
row - col along the other.

Time: O(n!). Space: O(n) apart from the answer.

Usual mistake: only checking the neighbouring squares on the diagonals. A queen
attacks the whole diagonal.
"""


def solve_n_queens(n: int) -> list[list[str]]:
    found: list[list[str]] = []
    placed: list[int] = []
    cols: set[int] = set()
    down: set[int] = set()
    up: set[int] = set()

    def walk(row: int) -> None:
        if row == n:
            found.append(["." * c + "Q" + "." * (n - c - 1) for c in placed])
            return
        for col in range(n):
            if col in cols or row - col in down or row + col in up:
                continue
            cols.add(col)
            down.add(row - col)
            up.add(row + col)
            placed.append(col)
            walk(row + 1)
            placed.pop()
            cols.remove(col)
            down.remove(row - col)
            up.remove(row + col)

    walk(0)
    return found
