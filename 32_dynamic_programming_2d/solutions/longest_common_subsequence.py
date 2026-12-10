"""
Longest Common Subsequence: worked solution

Idea: fill a table where cell (i, j) is the answer for the first i letters of
one string and the first j of the other. If the two letters match, add 1 to the
cell up and to the left. If not, take the larger of the cell above and the cell
to the left. You only need the previous row.

Time: O(len1 * len2). Space: O(len2).

Usual mistake: matching greedily, taking the first partner you find for each letter.
That can use up the rest of the other string too early.
"""


def longest_common_subsequence(text1: str, text2: str) -> int:
    previous = [0] * (len(text2) + 1)
    for a in text1:
        current = [0]
        for j, b in enumerate(text2):
            current.append(previous[j] + 1 if a == b else max(previous[j + 1], current[j]))
        previous = current
    return previous[-1]
