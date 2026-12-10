"""
Surrounded Regions: worked solution

Idea: turn the question around. Start from every "O" on the edge and mark all
the cells you can reach as safe. Every other "O" is surrounded.

Time: O(m * n). Space: O(m * n).

Usual mistake: searching again from every "O" to see whether it reaches the
edge, or using recursion that passes Python's depth limit on a large region.
"""


def capture_regions(board: list[list[str]]) -> None:
    rows, cols = len(board), len(board[0])
    stack = [(r, c) for r in range(rows) for c in range(cols)
             if r in (0, rows - 1) or c in (0, cols - 1)]
    while stack:
        r, c = stack.pop()
        if 0 <= r < rows and 0 <= c < cols and board[r][c] == "O":
            board[r][c] = "S"
            stack += ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1))
    for row in board:
        row[:] = ["O" if cell == "S" else "X" for cell in row]
