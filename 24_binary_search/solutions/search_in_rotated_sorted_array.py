"""
Search in Rotated Sorted Array: worked solution

Idea: cut the range in the middle and at least one half is still in order.
Check whether the target lies between the two ends of that half. If it does,
search there, otherwise search the other half.

Time: O(log n). Space: O(1).

Usual mistake: using `<` where `<=` is needed, so a two-item range or a target on the
edge of a half is missed.
"""


def search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        elif nums[mid] < target <= nums[hi]:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
