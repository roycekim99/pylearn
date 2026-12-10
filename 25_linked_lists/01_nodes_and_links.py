"""
Linked lists: nodes and links

A linked list is made of objects that point at each other. You should know
classes from chapter 09 and that two names can refer to one object. It is
worth learning because it makes you exact about what a name points at, which
is the source of many real bugs with shared objects.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A node is a value plus a reference
# ===========================================================================
section("1. A node is a value plus a reference")


# This is all a linked list is made of. toolkit.py has the same class, called
# ListNode, and the problems in this chapter use that one.
class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next             # another Node, or None at the end


# Build it from the back, because each node needs the one after it.
third = Node("router")
second = Node("storage-01", third)
head = Node("app-01", second)        # the first node is usually called head

demo("head.val")
demo("head.next.val")
demo("head.next.next.val")
demo("head.next.next.next")
demo("head.next is second")          # the same object, not a copy

# ===========================================================================
# 2. Walking the chain
# ===========================================================================
section("2. Walking the chain")


# There is no head[2]. You start at the front and follow next until None.
# A second name does the moving, so head still points at the start.
def show(head):
    parts = []
    node = head
    while node is not None:
        parts.append(node.val)
        node = node.next
    return " -> ".join(parts) or "(empty)"


demo("show(head)")
demo("show(None)")                   # an empty list is just None
note("Reaching the n-th node takes n steps. A Python list does it in one.")

# ===========================================================================
# 3. Adding and removing is a change of links
# ===========================================================================
section("3. Adding and removing is a change of links")

# To insert after `head`, point the new node at what follows FIRST, then point
# head at the new node. Nothing else moves.
extra = Node("pi")
extra.next = head.next
head.next = extra
demo("show(head)")

# To remove it again, make head skip over it.
head.next = head.next.next
demo("show(head)")
demo("extra.next.val")               # the removed node still points into the list

# The order matters. Here the link is overwritten before it was saved.
a = Node("a", Node("b", Node("c")))
new = Node("x")
a.next = new                         # nothing refers to b any more
new.next = a.next                    # a.next is new, so new points at itself
demo("new.next is new")
note("That is a loop. Walking this list would never end.")

# ===========================================================================
# 4. Two names on one chain
# ===========================================================================
section("4. Two names on one chain")


# Many list tasks keep two names at different nodes. This one compares each
# node with its neighbour to find the first place where the values go down.
def first_drop(head):
    behind, ahead = head, head.next if head else None
    while ahead:
        if ahead.val < behind.val:
            return ahead.val
        behind, ahead = ahead, ahead.next
    return None


temps = Node(18, Node(21, Node(25, Node(19, Node(22)))))
demo("first_drop(temps)")

# ===========================================================================
# 5. The dummy node
# ===========================================================================
section("5. The dummy node")


# Removing the first node is awkward, because no node comes before it. You can
# add a temporary one in front. It is called a dummy (or sentinel) node, and
# you return dummy.next at the end.
def drop_all(head, unwanted):
    dummy = Node(None, head)
    node = dummy
    while node.next:
        if node.next.val == unwanted:
            node.next = node.next.next
        else:
            node = node.next
    return dummy.next


songs = Node("ad", Node("intro", Node("ad", Node("chorus"))))
demo("show(drop_all(songs, 'ad'))")
note("The first song was removed with the same code as any other.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.


def ex_from_values(values: list) -> Node | None:
    """
    Build a chain of Node objects in the same order and return its head.
    ex_from_values([1, 2]) -> a node with val 1 whose next has val 2.
    An empty list gives None.
    """
    todo()


def ex_total(head: Node | None) -> int:
    """Return the sum of all values in the chain. 1 -> 2 -> 3 gives 6."""
    todo()


def ex_append(head: Node | None, val) -> Node:
    """
    Add a node holding val at the END of the chain and return the head.
    When head is None, the new node is the head.
    """
    todo()


def ex_repeat_each(head: Node | None) -> Node | None:
    """
    Change the chain in place so every node is followed by a new node with the
    same value, and return the head. 1 -> 2 gives 1 -> 1 -> 2 -> 2.
    """
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.


def _make(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def _values(head, limit=50):
    out = []
    while head and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


check("from_values", lambda: _values(ex_from_values([3, 1, 2])), [3, 1, 2])
check("from_values empty", ex_from_values, None, [])
check("total", ex_total, 6, _make([1, 2, 3]))
check("total empty", ex_total, 0, None)
check("append", lambda: _values(ex_append(_make([1, 2]), 3)), [1, 2, 3])
check("append to empty", lambda: _values(ex_append(None, 9)), [9])
check("repeat_each", lambda: _values(ex_repeat_each(_make([1, 2]))), [1, 1, 2, 2])
check("repeat_each empty", ex_repeat_each, None, None)

summary()
