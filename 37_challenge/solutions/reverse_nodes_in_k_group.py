"""
Reverse Nodes in k-Group: worked solution

Idea: keep the node just before the current group. First walk k steps to make
sure a whole group is there. Then reverse its pointers, starting with `previous`
set to the node after the group, so the old first node already links onward.
The old first node becomes the node before the next group.

Time: O(n). Space: O(1).

Usual mistake: reversing before checking the length, which flips the short
tail. Another one is losing the link from the previous group to the new first
node.
"""
from toolkit import ListNode


def reverse_k_group(head: ListNode, k: int) -> ListNode:
    dummy = ListNode(0, head)
    before = dummy
    while True:
        last = before
        for _ in range(k):
            last = last.next
            if last is None:
                return dummy.next
        first = before.next
        previous, node = last.next, first
        for _ in range(k):
            node.next, previous, node = previous, node, node.next
        before.next = last
        before = first
