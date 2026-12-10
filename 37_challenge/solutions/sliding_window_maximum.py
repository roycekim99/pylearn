"""
Sliding Window Maximum: worked solution

Idea: keep a deque of positions whose values go from largest to smallest.
Before adding a new value, drop smaller or equal values from the back, because
they can never be the maximum again. Drop the front when it leaves the window.
The front is always the maximum.

Time: O(n). Space: O(k).

Usual mistake: calling max() on every window, which is O(n * k). Another one is
storing values in the deque, so you cannot tell when the front has left.
"""
from collections import deque


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    window: deque[int] = deque()
    best = []
    for i, value in enumerate(nums):
        while window and nums[window[-1]] <= value:
            window.pop()
        window.append(i)
        if window[0] <= i - k:
            window.popleft()
        if i >= k - 1:
            best.append(nums[window[0]])
    return best
