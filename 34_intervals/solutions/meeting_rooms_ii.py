"""
Meeting Rooms II: worked solution

Idea: sort by start and keep a heap of the end times of rooms in use. When the
earliest end is not later than the new start, reuse that room. The heap size at
the end is the number of rooms you needed.

Time: O(n log n). Space: O(n).

Usual mistake: counting how many meetings overlap one meeting. Those others may not
overlap each other, so they can share a room.
"""


from heapq import heappush, heapreplace


def min_meeting_rooms(intervals: list[list[int]]) -> int:
    ends: list[int] = []
    for start, end in sorted(intervals):
        if ends and ends[0] <= start:
            heapreplace(ends, end)
        else:
            heappush(ends, end)
    return len(ends)
