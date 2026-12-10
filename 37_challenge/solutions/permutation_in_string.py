"""
Permutation in String: worked solution

Idea: slide a window of length len(s1) over s2 and keep a count of the letters
inside it. Each step adds one letter and removes one, so you never recount the
whole window. The window matches when its counts equal the counts of s1.

Time: O(26 * n). Space: O(26).

Usual mistake: sorting or recounting every window, which does the same work
again and again. Another one is comparing sets, which loses the counts.
"""


def check_inclusion(s1: str, s2: str) -> bool:
    k = len(s1)
    if k > len(s2):
        return False
    need = [0] * 26
    have = [0] * 26
    for ch in s1:
        need[ord(ch) - 97] += 1
    for i, ch in enumerate(s2):
        have[ord(ch) - 97] += 1
        if i >= k:
            have[ord(s2[i - k]) - 97] -= 1
        if have == need:
            return True
    return False
