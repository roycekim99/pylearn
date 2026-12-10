"""
Minimum Window Substring: worked solution

Idea: count what t needs and how many characters are still missing. Move
the right end forward. Once nothing is missing, move the left end forward while
the window still covers t, and keep the shortest window you saw.

Time: O(len(s) + len(t)). Space: O(number of different letters).

Usual mistake: checking only that each letter is present, which ignores repeats in
t. Another is recounting the whole window at every step.
"""


from collections import Counter


def min_window(s: str, t: str) -> str:
    need = Counter(t)
    missing = len(t)
    start = 0
    best_start, best_end = 0, len(s) + 1
    for end, char in enumerate(s, 1):
        if need[char] > 0:
            missing -= 1
        need[char] -= 1
        if missing:
            continue
        while need[s[start]] < 0:
            need[s[start]] += 1
            start += 1
        if end - start < best_end - best_start:
            best_start, best_end = start, end
    return "" if best_end > len(s) else s[best_start:best_end]
