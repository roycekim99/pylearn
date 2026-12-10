"""
Palindrome Partitioning: worked solution

Idea: choose where the first piece ends. If that piece is a palindrome, solve
the rest of the string the same way and put the piece in front of each result.

Time: O(n * 2^n). Space: O(n * 2^n) with the cached results.

Usual mistake: only cutting off the longest palindrome at each step, which
misses all the shorter cuts.
"""
from functools import cache


def partition(s: str) -> list[list[str]]:
    @cache
    def ways(start: int) -> list[list[str]]:
        if start == len(s):
            return [[]]
        found = []
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if piece == piece[::-1]:
                found += [[piece] + rest for rest in ways(end)]
        return found

    return ways(0)
