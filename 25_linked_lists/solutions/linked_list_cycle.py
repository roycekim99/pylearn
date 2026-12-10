"""
Linked List Cycle: worked solution

Idea: move one pointer one node at a time and another two nodes at a time. If
there is a loop, the fast one comes round and lands on the slow one. If there
is no loop, the fast one reaches the end.

Time: O(n). Space: O(1).

Usual mistake: remembering the values you have seen instead of the nodes, which
reports a cycle for a list with repeated values. A set of nodes is correct but
uses O(n) memory.
"""
from toolkit import ListNode


def has_cycle(head: ListNode | None) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False
