"""
Minimum Interval to Include Each Query: worked solution

Idea: answer the queries from small to large. Push every interval that has started
onto a heap ordered by size. Pop the top while it has already ended. What is on
top is the answer.

Time: O((n + q) log(n + q)). Space: O(n + q).

Usual mistake: scanning every interval for every query, or returning answers in sorted
order instead of the order asked.
"""

from heapq import heappop, heappush


def min_interval(intervals: list[list[int]], queries: list[int]) -> list[int]:
    ordered = sorted(intervals)
    answers, started, i = {}, [], 0
    for q in sorted(queries):
        while i < len(ordered) and ordered[i][0] <= q:
            left, right = ordered[i]
            heappush(started, (right - left + 1, right))
            i += 1
        while started and started[0][1] < q:
            heappop(started)
        answers[q] = started[0][0] if started else -1
    return [answers[q] for q in queries]
