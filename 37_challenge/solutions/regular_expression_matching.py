"""
Regular Expression Matching: worked solution

Idea: `match(i, j)` asks whether s from i matches p from j. With a star ahead you
either skip the pair, or use it on one character and stay on the same pair.
Cache the answers.

Time: O(len(s) * len(p)). Space: O(len(s) * len(p)).

Usual mistake: letting a star take as many characters as it can and never giving any back.
"""

from functools import cache


def is_match(s: str, p: str) -> bool:
    @cache
    def match(i: int, j: int) -> bool:
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], ".")
        if p[j + 1:j + 2] == "*":
            return match(i, j + 2) or (first and match(i + 1, j))
        return first and match(i + 1, j + 1)

    return match(0, 0)
