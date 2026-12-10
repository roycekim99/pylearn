"""
Three Sum: worked solution

Idea: sort the list. Fix the smallest number of the triplet, then move two
indexes inwards from both ends of the rest: raise the left one when the sum is
too small and lower the right one when it is too big. Skip equal neighbours so
no triplet is reported twice.

Time: O(n * n). Space: O(n) for the sorted copy.

Usual mistake: trying all three-way combinations, or forgetting to skip repeated
values and returning the same triplet several times.
"""


def three_sum(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    out = []
    for i, first in enumerate(nums):
        if first > 0:
            break
        if i and first == nums[i - 1]:
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = first + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                out.append([first, nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
    return out
