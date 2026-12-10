"""
Kth Largest Element in an Array: worked solution

Idea: keep a min-heap holding the k largest values seen. When it grows past k,
drop the smallest. At the end the smallest in the heap is your answer.

Time: O(n log k). Space: O(k). Sorting is O(n log n) and also fine here, and
quickselect is O(n) on average.

Usual mistake: removing duplicates with set() first. Repeated values count.
"""
import heapq


def find_kth_largest(nums: list[int], k: int) -> int:
    heap = nums[:k]
    heapq.heapify(heap)
    for n in nums[k:]:
        heapq.heappushpop(heap, n)
    return heap[0]
