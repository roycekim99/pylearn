"""
Missing Number: worked solution

Idea: XOR of a number with itself is 0. XOR together every index from 0 to n
and every value in the list. Everything pairs up and cancels except the missing
number.

Time: O(n). Space: O(1).

Usual mistake: forgetting to include n itself, since the list indices only go up to
n - 1.
"""


def missing_number(nums: list[int]) -> int:
    result = len(nums)
    for i, n in enumerate(nums):
        result ^= i ^ n
    return result
