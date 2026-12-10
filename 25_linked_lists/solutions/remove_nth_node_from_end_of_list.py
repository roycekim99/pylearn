"""
Remove Nth Node From End of List: worked solution

Idea: keep two pointers `n` nodes apart. When the front one reaches the end,
the back one is just before the node you want to delete. A dummy node in front
of the head means deleting the head needs no special case.

Time: O(length), one pass. Space: O(1).

Usual mistake: forgetting that the node to delete can be the head, so the
returned head is wrong.
"""
from toolkit import ListNode


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    dummy = ListNode(0, head)
    front = back = dummy
    for _ in range(n):
        front = front.next
    while front.next:
        front, back = front.next, back.next
    back.next = back.next.next
    return dummy.next
