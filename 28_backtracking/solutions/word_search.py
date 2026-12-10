"""
Word Search: worked solution

Idea: from every cell, try to match the word letter by letter. Mark the cell
you are standing on so the walk cannot return to it, try the four neighbours,
then put the letter back before you leave.

Time: O(rows * cols * 3^len(word)). Space: O(len(word)) for the recursion.

Usual mistake: never putting the letter back, so a failed attempt blocks cells
that a later attempt needs.
"""


def exist(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def walk(r: int, c: int, i: int) -> bool:
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        if i == len(word) - 1:
            return True
        board[r][c] = "#"
        found = (walk(r + 1, c, i + 1) or walk(r - 1, c, i + 1)
                 or walk(r, c + 1, i + 1) or walk(r, c - 1, i + 1))
        board[r][c] = word[i]
        return found

    return any(walk(r, c, 0) for r in range(rows) for c in range(cols))
