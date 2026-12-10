"""
Reverse Integer: worked solution

Idea: reverse the digits of the absolute value, put the sign back, then check the
range.

Time: O(number of digits). Space: O(number of digits).

Usual mistake: forgetting the range check because Python integers never overflow, or
reversing the minus sign along with the digits.
"""


def reverse(x: int) -> int:
    result = int(str(abs(x))[::-1])
    if x < 0:
        result = -result
    return result if -2**31 <= result < 2**31 else 0
