"""
Product of Array Except Self: worked solution

Idea: the answer at i is (product of everything left of i) times (product
of everything right of i). Walk left to right storing the left products, then
walk right to left multiplying in the right products.

Time: O(n). Space: O(1) besides the answer.

Usual mistake: multiplying everything and dividing by nums[i]. It breaks on zeros,
and the problem does not allow division.
"""


def product_except_self(nums: list[int]) -> list[int]:
    out = []
    left = 1
    for n in nums:
        out.append(left)
        left *= n
    right = 1
    for i in range(len(nums) - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out
