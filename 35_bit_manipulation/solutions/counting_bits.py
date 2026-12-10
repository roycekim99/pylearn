"""
Counting Bits: worked solution

Idea: i has the same bits as i >> 1, plus its own last bit. Since i >> 1 is
smaller than i, its count is already in the list.

Time: O(n). Space: O(n) for the result.

Usual mistake: returning n entries when the list needs n + 1, because 0 and n are both
included.
"""


def count_bits(n: int) -> list[int]:
    counts = [0] * (n + 1)
    for i in range(1, n + 1):
        counts[i] = counts[i >> 1] + (i & 1)
    return counts
