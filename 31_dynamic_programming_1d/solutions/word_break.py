"""
Word Break: worked solution

Idea: ok[i] says whether the first i characters can be cut into words. It is
true when some word ends at position i and the part before that word is ok.

Time: O(n * m * k) for n characters, m words of length k. Space: O(n).

Usual mistake: cutting off the first word that matches and never going back. Also,
plain recursion without remembering failed positions takes far too long.
"""


def word_break(s: str, word_dict: list[str]) -> bool:
    ok = [True] + [False] * len(s)
    for end in range(1, len(s) + 1):
        ok[end] = any(
            len(word) <= end and ok[end - len(word)] and s.startswith(word, end - len(word))
            for word in word_dict
        )
    return ok[-1]
