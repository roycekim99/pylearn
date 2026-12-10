"""
Number of 1 Bits: worked solution

Idea: n & (n - 1) turns off the lowest 1 bit of n. Count how many times you
can do that before n becomes 0.

Time: O(number of 1 bits). Space: O(1).

Usual mistake: shifting right but testing the wrong end, or stopping the loop one bit
early and missing the highest 1.
"""


def hamming_weight(n: int) -> int:
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count
