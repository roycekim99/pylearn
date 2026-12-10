"""
Container With Most Water: worked solution

Idea: start with the widest pair. The shorter line limits the water, and
keeping it while the width shrinks can never help, so move that end inwards.

Time: O(n). Space: O(1).

Usual mistake: moving the taller line, or assuming the two tallest lines win. Width
counts too.
"""


def max_area(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        if height[left] < height[right]:
            best = max(best, height[left] * (right - left))
            left += 1
        else:
            best = max(best, height[right] * (right - left))
            right -= 1
    return best
