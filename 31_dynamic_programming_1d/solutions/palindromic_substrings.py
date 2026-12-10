"""
Palindromic Substrings: worked solution

Idea: try every middle (each character and each gap between two). Grow
outward while the ends match, and add one to the count for every step that
still matches.

Time: O(n^2). Space: O(1).

Usual mistake: counting different strings with a set. The question counts positions,
so "aaa" has 6 and not 3.
"""


def count_substrings(s: str) -> int:
    total = 0
    for middle in range(len(s)):
        for left, right in ((middle, middle), (middle, middle + 1)):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                total += 1
                left, right = left - 1, right + 1
    return total
