"""
Find Median from Data Stream: worked solution

Idea: split the numbers into a lower half and an upper half. Keep the lower
half in a max-heap and the upper half in a min-heap, so the two middle values
sit at the tops. heapq only does min-heaps, so the lower half stores negated
numbers. After each add the lower half has the same size as the upper half, or
one more.

Time: O(log n) per add, O(1) per median. Space: O(n).

Usual mistake: pushing the new number straight onto whichever heap is smaller.
It can belong in the other half. Pass it through one heap first and move that
heap's top across.
"""
from heapq import heappop, heappush, heappushpop


class MedianFinder:
    def __init__(self) -> None:
        self.low: list[int] = []   # negated, so low[0] is the largest of the lower half
        self.high: list[int] = []

    def add_num(self, num: int) -> None:
        heappush(self.high, -heappushpop(self.low, -num))
        if len(self.high) > len(self.low):
            heappush(self.low, -heappop(self.high))

    def find_median(self) -> float:
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (self.high[0] - self.low[0]) / 2
