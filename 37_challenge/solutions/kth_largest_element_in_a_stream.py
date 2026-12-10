"""
Kth Largest Element in a Stream: worked solution

Idea: you only ever need the k largest scores. Keep them in a min-heap of size
k, and the smallest one in that heap is the k-th largest overall.

Time: O(n log k) to build, O(log k) per add. Space: O(k).

Usual mistake: sorting the whole list again on every add. It gives the right
answers and is far too slow once there are many calls.
"""
import heapq


class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap: list[int] = []
        for n in nums:
            self.add(n)

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        else:
            heapq.heappushpop(self.heap, val)
        return self.heap[0]
