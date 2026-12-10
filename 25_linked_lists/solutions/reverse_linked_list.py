"""
Reverse Linked List: worked solution

Idea: walk the list and point every node back at the one before it. You keep
two names, the node behind you and the node you are on, and you save the next
node before you overwrite the link.

Time: O(n). Space: O(1).

Usual mistake: setting `node.next` first and then trying to move forward, which
loses the rest of the list. A recursive version is also fine in other settings,
but Python stops at about 1000 nested calls and the list can have 5000 nodes.
"""
from toolkit import ListNode


def reverse_list(head: ListNode | None) -> ListNode | None:
    previous = None
    while head is not None:
        head.next, previous, head = previous, head, head.next
    return previous
