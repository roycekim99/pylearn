"""
Last Stone Weight: worked solution

Idea: you keep asking for the largest item while the pile changes, which is
what a heap is for. heapq only gives the smallest, so store negated weights.

Time: O(n log n). Space: O(n).

Usual mistake: sorting once and pairing neighbours. The leftover stone has to
go back into the pile, and it may be heavier than the next pair.
"""
import heapq


def last_stone_weight(stones: list[int]) -> int:
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        first, second = -heapq.heappop(heap), -heapq.heappop(heap)
        if first != second:
            heapq.heappush(heap, second - first)
    return -heap[0] if heap else 0
