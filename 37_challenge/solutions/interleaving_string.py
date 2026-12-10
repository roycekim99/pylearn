"""
Interleaving String: worked solution

Idea: after using i characters of s1 and j of s2 you have built i + j characters
of s3. Mark which (i, j) pairs can be reached, one row at a time.

Time: O(m * n). Space: O(n).

Usual mistake: walking with two pointers and always preferring s1. When both strings offer
the same letter you have to keep both options.
"""


def is_interleave(s1: str, s2: str, s3: str) -> bool:
    if len(s1) + len(s2) != len(s3):
        return False
    row = [False] * (len(s2) + 1)
    for i in range(len(s1) + 1):
        for j in range(len(s2) + 1):
            if i == 0 and j == 0:
                row[j] = True
                continue
            from_s1 = i > 0 and row[j] and s1[i - 1] == s3[i + j - 1]
            from_s2 = j > 0 and row[j - 1] and s2[j - 1] == s3[i + j - 1]
            row[j] = from_s1 or from_s2
    return row[-1]
