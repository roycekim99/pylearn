"""
Plus One: worked solution

Idea: start at the right. A 9 becomes 0 and the carry moves left. Any other digit
goes up by one and you are done. If every digit was 9, put a 1 in front.

Time: O(n). Space: O(n) for the copy.

Usual mistake: only changing the last digit, which can leave a 10 in the list.
"""


def plus_one(digits: list[int]) -> list[int]:
    out = digits.copy()
    for i in range(len(out) - 1, -1, -1):
        if out[i] < 9:
            out[i] += 1
            return out
        out[i] = 0
    return [1, *out]
