"""
Binary Search: worked solution

Idea: keep a range that must contain the target if it exists. Look at the
middle. If it is too small, drop the left half including the middle. If it is
too big, drop the right half.

Time: O(log n). Space: O(1).

Usual mistake: writing while low < high with an inclusive high, which skips the
last candidate. Setting low = mid can also loop forever.
"""


def binary_search(nums: list[int], target: int) -> int:
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
