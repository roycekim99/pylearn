"""
Non-overlapping Intervals: worked solution

Idea: keep as many intervals as you can. Sort by end, then keep each one that
starts at or after the end of the last one you kept. Ending early leaves the
most room for the rest. Everything you did not keep is removed.

Time: O(n log n). Space: O(n) for the sorted copy.

Usual mistake: sorting by start and keeping the first one. A long interval that
starts early then blocks many short ones.
"""


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    removed = 0
    free_from = None
    for start, end in sorted(intervals, key=lambda pair: pair[1]):
        if free_from is None or start >= free_from:
            free_from = end
        else:
            removed += 1
    return removed
