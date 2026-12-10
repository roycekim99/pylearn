"""
Distinct Subsequences: worked solution

Idea: `ways[j]` counts how often the first j letters of t appear in the part of s
read so far. A new letter of s extends every shorter match that needs it.

Time: O(len(s) * len(t)). Space: O(len(t)).

Usual mistake: updating `ways` from left to right, which lets one letter of s be used
twice. Go from right to left.
"""


def num_distinct(s: str, t: str) -> int:
    ways = [1] + [0] * len(t)
    for ch in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == ch:
                ways[j] += ways[j - 1]
    return ways[-1]
