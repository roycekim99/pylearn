"""
Valid Parenthesis String: worked solution

Idea: track the lowest and highest number of open brackets that are possible. A
star lowers the low and raises the high. If the high goes below zero you fail.
Never let the low go below zero.

Time: O(n). Space: O(1).

Usual mistake: only comparing how many stars there are with how many brackets are
unmatched, which ignores their order.
"""


def check_valid_string(s: str) -> bool:
    low = high = 0
    for ch in s:
        low += 1 if ch == "(" else -1
        high += -1 if ch == ")" else 1
        if high < 0:
            return False
        low = max(low, 0)
    return low == 0
