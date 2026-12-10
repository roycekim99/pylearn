"""
Two Sum II: worked solution

Idea: put one pointer at each end. If the sum is too small, the left number
cannot be part of the answer with anything that is left, so move left up. If
the sum is too big, move right down.

Time: O(n). Space: O(1).

Usual mistake: returning positions that start at 0. This problem counts from 1.
"""


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []
