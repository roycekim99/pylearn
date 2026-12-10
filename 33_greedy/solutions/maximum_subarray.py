"""
Maximum Subarray: worked solution

Idea: walk the list with the sum of the best run ending here. If the sum
before this element is negative, drop it and start again at this element.

Time: O(n). Space: O(1).

Usual mistake: starting the best sum at 0. A list of only negative numbers then
returns 0, which is not the sum of any run.
"""


def max_sub_array(nums: list[int]) -> int:
    best = here = nums[0]
    for n in nums[1:]:
        here = max(n, here + n)
        best = max(best, here)
    return best
