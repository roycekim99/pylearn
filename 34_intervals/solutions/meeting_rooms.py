"""
Meeting Rooms: worked solution

Idea: sort the meetings by start time. After that a clash can only be between
two neighbours, so check that each one starts after the one before it ended.

Time: O(n log n). Space: O(n) for the sorted copy.

Usual mistake: checking neighbours without sorting first, or using <= so that back to
back meetings count as a clash.
"""


from itertools import pairwise


def can_attend_meetings(intervals: list[list[int]]) -> bool:
    return all(first[1] <= second[0] for first, second in pairwise(sorted(intervals)))
