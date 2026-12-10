"""
Edit Distance: worked solution

Idea: compare prefixes. If the last letters match, no step is needed. If not,
take the cheapest of replace, delete or insert and add one. Keep one row of the
table at a time.

Time: O(m * n). Space: O(n).

Usual mistake: comparing the words position by position. One insert at the front shifts
every later letter.
"""


def min_distance(word1: str, word2: str) -> int:
    row = list(range(len(word2) + 1))
    for i, a in enumerate(word1, 1):
        diagonal, row[0] = row[0], i
        for j, b in enumerate(word2, 1):
            best = diagonal if a == b else 1 + min(diagonal, row[j], row[j - 1])
            diagonal, row[j] = row[j], best
    return row[-1]
