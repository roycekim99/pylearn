"""
Merge k Sorted Lists: worked solution

Idea: keep the front node of every list in a heap (`heapq`). Take the smallest,
add it to the result, and push the node that follows it. The heap entry carries
the list index so that equal values never make Python compare two nodes.

Time: O(N log k) for N nodes in total. Space: O(k).

Usual mistake: pushing `(node.val, node)`, which raises TypeError when two
values tie. Merging the lists one after another into the result is correct but
walks the growing result k times.
"""
import heapq

from toolkit import ListNode


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
