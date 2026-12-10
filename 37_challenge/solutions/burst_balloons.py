"""
Burst Balloons: worked solution

Idea: choose which balloon is popped last inside a range. Its neighbours are then
the two ends of the range, and the left and right parts no longer affect each
other.

Time: O(n^3). Space: O(n^2).

Usual mistake: choosing which balloon to pop first. Then the two sides share neighbours and
cannot be solved on their own.
"""


def max_coins(nums: list[int]) -> int:
    row = [1, *nums, 1]
    size = len(row)
    best = [[0] * size for _ in range(size)]
    for width in range(2, size):
        for left in range(size - width):
            right = left + width
            ends = row[left] * row[right]
            best[left][right] = max(best[left][k] + best[k][right] + ends * row[k]
                                    for k in range(left + 1, right))
    return best[0][-1]
