# Solutions: 25 linked lists

Try for 15 minutes before you look.

## 01_nodes_and_links.py

```python
def ex_from_values(values: list) -> Node | None:
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def ex_total(head: Node | None) -> int:
    total = 0
    while head:
        total += head.val
        head = head.next
    return total


def ex_append(head: Node | None, val) -> Node:
    dummy = Node(None, head)
    node = dummy
    while node.next:
        node = node.next
    node.next = Node(val)
    return dummy.next


def ex_repeat_each(head: Node | None) -> Node | None:
    node = head
    while node:
        node.next = Node(node.val, node.next)
        node = node.next.next        # skip the copy you just added
    return head
```
