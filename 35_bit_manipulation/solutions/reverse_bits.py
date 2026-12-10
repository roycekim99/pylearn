"""
Reverse Bits: worked solution

Idea: take bits off the low end of n one at a time and push each onto the low
end of the result. Do it exactly 32 times.

Time: O(32). Space: O(1).

Usual mistake: looping while n is not 0. The leading zeros then never move to the other
end, and the result is too small.
"""


def reverse_bits(n: int) -> int:
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result
