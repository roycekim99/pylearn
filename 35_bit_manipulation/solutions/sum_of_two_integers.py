"""
Sum of Two Integers: worked solution

Idea: a ^ b adds the bits without carrying, and (a & b) << 1 is the carry.
Repeat until there is no carry. Python integers grow forever, so keep only 32
bits at each step and turn the result back into a signed number at the end.

Time: O(32). Space: O(1).

Usual mistake: leaving out the 32-bit mask. With a negative number the carry then moves
left forever and the loop never ends.
"""


def get_sum(a: int, b: int) -> int:
    mask = 0xFFFFFFFF
    a, b = a & mask, b & mask
    while b:
        a, b = a ^ b, ((a & b) << 1) & mask
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)
