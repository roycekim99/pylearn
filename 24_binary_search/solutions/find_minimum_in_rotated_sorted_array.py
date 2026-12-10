"""
Find Minimum in Rotated Sorted Array: worked solution

Idea: compare the middle value with the last value of the range. If the
middle is bigger, the drop is to its right. If not, the smallest value is the
middle one or something left of it.

Time: O(log n). Space: O(1).

Usual mistake: comparing the middle with the first value, which fails when the range
is already in order. Another is writing `hi = mid - 1` and skipping past the
smallest value.
"""


def find_min(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]
