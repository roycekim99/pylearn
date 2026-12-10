"""
Merge Two Sorted Lists: worked solution

Idea: start with a throwaway node (a "dummy") and keep hanging the smaller of
the two front nodes onto the end. When one list runs out, attach what is left
of the other.

Time: O(n + m). Space: O(1).

Usual mistake: stopping when one list ends and forgetting to attach the rest of
the other one.
"""
from toolkit import ListNode


def merge_two_lists(list1: ListNode | None,
                    list2: ListNode | None) -> ListNode | None:
    dummy = tail = ListNode()
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next, list1 = list1, list1.next
        else:
            tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 or list2
    return dummy.next
