"""
Copy List with Random Pointer: worked solution

Idea: make one new node for every old node first and keep a dict from old to
new. Then walk the list again and set `next` and `random` through the dict.
With None mapped to None you need no special cases.

Time: O(n). Space: O(n).

Usual mistake: setting copy.random = old.random, which points back into the
original list. Matching nodes by value also fails when values repeat.
"""
from toolkit import RandomNode


def copy_random_list(head: RandomNode | None) -> RandomNode | None:
    copies: dict = {None: None}
    node = head
    while node:
        copies[node] = RandomNode(node.val)
        node = node.next
    node = head
    while node:
        copies[node].next = copies[node.next]
        copies[node].random = copies[node.random]
        node = node.next
    return copies[head]
