"""
Single Number: worked solution

Idea: XOR of a number with itself is 0, and XOR with 0 changes nothing. XOR the
whole list and only the single value is left.

Time: O(n). Space: O(1).

Usual mistake: using `nums.count(x)` inside a loop, which takes O(n^2).
"""

from functools import reduce
from operator import xor


def single_number(nums: list[int]) -> int:
    return reduce(xor, nums, 0)
