"""
Maximum Product Subarray: worked solution

Idea: keep both the largest and the smallest product of a run ending at the
current element. A negative number turns the smallest into the largest, so you
need both.

Time: O(n). Space: O(1).

Usual mistake: keeping only the largest product, as you would for sums. You then
lose a very negative product that a later negative number would flip.
"""


def max_product(nums: list[int]) -> int:
    best = high = low = nums[0]
    for n in nums[1:]:
        options = (n, high * n, low * n)
        high, low = max(options), min(options)
        best = max(best, high)
    return best
