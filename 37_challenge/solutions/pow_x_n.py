"""
Pow(x, n): worked solution

Idea: x to the n is (x squared) to the n // 2, with one extra x when n is odd. So
you square the base and halve the exponent.

Time: O(log n). Space: O(1).

Usual mistake: multiplying n times in a loop, which is far too slow for a huge n, or
forgetting that n can be negative.
"""


def my_pow(x: float, n: int) -> float:
    if n < 0:
        x, n = 1 / x, -n
    result = 1.0
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result
