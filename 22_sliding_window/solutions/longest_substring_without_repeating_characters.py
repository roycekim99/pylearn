"""
Longest Substring Without Repeating Characters: worked solution

Idea: keep a window with no repeats and remember where each character was
last seen. When the new character is already inside the window, move the start
to just after its old position.

Time: O(n). Space: O(number of different characters).

Usual mistake: moving the start backwards. An old copy that is already left of the
window must be ignored, as in "abba".
"""


def length_of_longest_substring(s: str) -> int:
    last: dict[str, int] = {}
    start = best = 0
    for i, char in enumerate(s):
        if last.get(char, -1) >= start:
            start = last[char] + 1
        last[char] = i
        best = max(best, i - start + 1)
    return best
