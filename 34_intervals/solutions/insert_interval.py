"""
Insert Interval: worked solution

Idea: handle three groups in order. Intervals that end before the new one
starts are copied. Intervals that overlap it are absorbed by widening it.
Everything left is copied after it.

Time: O(n). Space: O(n).

Usual mistake: using < where touching intervals need <=, or forgetting to add the new
interval when it belongs at the very end.
"""


def insert(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    start, end = new_interval
    before, after = [], []
    for a, b in intervals:
        if b < start:
            before.append([a, b])
        elif a > end:
            after.append([a, b])
        else:
            start, end = min(start, a), max(end, b)
    return before + [[start, end]] + after
