"""
Partition Labels: worked solution

Idea: note the last position of every letter. While scanning, the current piece
must reach at least the last position of each letter in it. When you get there,
cut.

Time: O(n). Space: O(1), since there are only 26 letters.

Usual mistake: ending the piece at the last copy of its first letter, without checking the
letters inside.
"""


def partition_labels(s: str) -> list[int]:
    last = {ch: i for i, ch in enumerate(s)}
    sizes, start, end = [], 0, 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes
