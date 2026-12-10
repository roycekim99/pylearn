"""
Merge Intervals: worked solution

Idea: sort by start. Then each interval either overlaps the last one you
kept, so you stretch its end, or it starts later and you keep it as a new one.

Time: O(n log n). Space: O(n).

Usual mistake: setting the end to the new interval's end. When one interval holds
another you have to keep the larger end with max().
"""


def merge(intervals: list[list[int]]) -> list[list[int]]:
    out: list[list[int]] = []
    for start, end in sorted(intervals):
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out
