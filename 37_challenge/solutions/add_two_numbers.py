"""
Add Two Numbers: worked solution

Idea: add the way you do on paper. Walk both lists together, add the two digits
and the carry, write the last digit of that sum and carry the rest. Keep going
while either list or the carry has something left. A dummy head node saves you
from treating the first digit differently.

Time: O(max(m, n)). Space: O(max(m, n)) for the result.

Usual mistake: stopping when both lists end and dropping the last carry.
"""
from toolkit import ListNode


def add_two_numbers(l1: ListNode, l2: ListNode) -> ListNode:
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
    return dummy.next
