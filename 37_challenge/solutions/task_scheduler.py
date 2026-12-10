"""
Task Scheduler: worked solution

Idea: the most common letter sets the shape. If it appears `top` times, you
need top - 1 blocks of n + 1 slots, then one last slot for each letter that
appears `top` times. If there are more tasks than that, no idle slot is needed
and the answer is just the number of tasks.

Time: O(len(tasks)). Space: O(1), since there are 26 letters.

Usual mistake: returning the formula without the max, which is too small when
there are many different letters.
"""
from collections import Counter


def least_interval(tasks: list[str], n: int) -> int:
    counts = Counter(tasks).values()
    top = max(counts)
    tied = sum(1 for c in counts if c == top)
    return max(len(tasks), (top - 1) * (n + 1) + tied)
