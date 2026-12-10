"""
Decode Ways: worked solution

Idea: the last letter of a reading used either one digit or two. The number
of readings of a prefix is the readings before its last digit (if that digit is
not 0) plus the readings before its last two digits (if they spell 10 to 26).

Time: O(n). Space: O(1).

Usual mistake: treating "06" as 6, or forgetting that a "0" with no 1 or 2 before it
makes the whole string impossible.
"""


def num_decodings(s: str) -> int:
    two_back, one_back = 0, 1
    for i, digit in enumerate(s):
        ways = one_back if digit != "0" else 0
        if i and "10" <= s[i - 1:i + 1] <= "26":
            ways += two_back
        two_back, one_back = one_back, ways
    return one_back
