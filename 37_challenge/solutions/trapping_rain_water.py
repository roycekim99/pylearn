"""
Trapping Rain Water: worked solution

Idea: the water above a bar is min(tallest to its left, tallest to its right)
minus its height. Walk two pointers inward and keep the tallest bar seen from
each side. The side with the smaller tallest bar already knows its water level,
so count it and move that pointer.

Time: O(n). Space: O(1).

Usual mistake: scanning left and right again for every bar, which is O(n^2).
Another one is only looking at the nearest taller bar on each side.
"""


def trap(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left <= right:
        if left_max <= right_max:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water
