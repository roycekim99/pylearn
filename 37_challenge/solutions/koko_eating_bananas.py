"""
Koko Eating Bananas: worked solution

Idea: if a speed is fast enough, every higher speed is too. That lets you
binary search the speed between 1 and the largest pile. The hours needed at
speed k are the sum of each pile divided by k, rounded up.

Time: O(n log m), where m is the largest pile. Space: O(1).

Usual mistake: trying speeds one by one from 1. Another one is dividing the
total number of bananas by h, which ignores that each hour covers one pile.
"""


def min_eating_speed(piles: list[int], h: int) -> int:
    low, high = 1, max(piles)
    while low < high:
        speed = (low + high) // 2
        if sum((pile + speed - 1) // speed for pile in piles) <= h:
            high = speed
        else:
            low = speed + 1
    return low
