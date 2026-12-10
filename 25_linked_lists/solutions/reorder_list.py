"""
Reorder List: worked solution

Idea: three steps. Find the middle with one pointer that moves one node and one
that moves two. Reverse the second half. Then take nodes from the two halves in
turn.

Time: O(n). Space: O(1).

Usual mistake: not cutting the link between the halves, which leaves a cycle at
the end. Walking to the tail again for every node also works on small lists but
takes O(n^2).
"""
from toolkit import ListNode


def reorder_list(head: ListNode | None) -> None:
    slow, fast = head, head.next
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next

    back, slow.next = slow.next, None
    previous = None
    while back:
        back.next, previous, back = previous, back, back.next

    front, back = head, previous
    while back:
        front.next, front = back, front.next
        back.next, back = front, back.next
