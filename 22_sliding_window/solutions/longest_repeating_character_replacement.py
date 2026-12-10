"""
Longest Repeating Character Replacement: worked solution

Idea: a window works when its length minus the count of its most common
letter is at most k. Grow the window one letter at a time. When it stops
working, slide it forward by one so it keeps its best size.

Time: O(n). Space: O(1), since there are 26 letters.

Usual mistake: recounting every window from scratch. Keep one running count and
update it as letters enter and leave. The highest count never needs to go down,
because only a higher count can give a longer answer.
"""


def character_replacement(s: str, k: int) -> int:
    counts: dict[str, int] = {}
    most = start = 0
    for i, char in enumerate(s):
        counts[char] = counts.get(char, 0) + 1
        most = max(most, counts[char])
        if i - start + 1 - most > k:
            counts[s[start]] -= 1
            start += 1
    return len(s) - start
