"""
Word Search II: worked solution

Idea: put all the words in one trie and walk the board and the trie together.
A step is allowed only if the trie has that letter next, so thousands of words
are searched in a single pass. When you find a word, remove it from the trie,
and drop branches that have nothing left in them.

Time: O(rows * cols * 3^10) in the worst case, plus the letters in the words.
Space: O(total letters in the words).

Usual mistake: running Word Search once per word. It repeats the same walk
thousands of times.
"""

END = "$"


def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    root: dict = {}
    for word in words:
        node = root
        for ch in word:
            node = node.setdefault(ch, {})
        node[END] = word

    rows, cols = len(board), len(board[0])
    found: list[str] = []

    def walk(r: int, c: int, parent: dict) -> None:
        ch = board[r][c]
        node = parent.get(ch)
        if node is None:
            return
        if END in node:
            found.append(node.pop(END))
        board[r][c] = "#"
        for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= y < rows and 0 <= x < cols:
                walk(y, x, node)
        board[r][c] = ch
        if not node:
            del parent[ch]

    for r in range(rows):
        for c in range(cols):
            walk(r, c, root)
    return found
