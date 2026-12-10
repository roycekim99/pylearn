"""
Copy List with Random Pointer (LeetCode 138)
Pattern: Linked list

You get the head of a linked list of RandomNode objects. Each node has `val`,
`next`, and `random`, which points to any node in the list or to None. Build a
deep copy: all new nodes with the same values, where every `next` and `random`
in the copy points inside the copy. Return the head of the copy and leave the
original unchanged.

The tests write a list as [value, random_index] pairs, where random_index is
the position of the node that `random` points to, or None.

Examples:
    [[4, None], [9, 0]]   ->  a new list with the same shape
    []                    ->  None

Constraints:
    0 <= number of nodes <= 1000
    -10_000 <= node.val <= 10_000
    node.random is None or a node in the list
"""
from toolkit import RandomNode, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def copy_random_list(head: RandomNode | None) -> RandomNode | None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def build(pairs):
        nodes = [RandomNode(val) for val, _ in pairs]
        for i, (_, target) in enumerate(pairs):
            nodes[i].next = nodes[i + 1] if i + 1 < len(nodes) else None
            nodes[i].random = None if target is None else nodes[target]
        return nodes

    def walk(head):
        nodes = []
        while head is not None and len(nodes) <= 1000:
            nodes.append(head)
            head = head.next
        return nodes

    def pairs_of(nodes):
        where = {id(node): i for i, node in enumerate(nodes)}
        return [[n.val, None if n.random is None else where.get(id(n.random), "outside")]
                for n in nodes]

    def copied(pairs):
        original = build(pairs)
        head = solve(original[0] if original else None)
        copy = walk(head)
        if {id(n) for n in copy} & {id(n) for n in original}:
            return "the copy reuses original nodes"
        wired = all(a.next is b for a, b in zip(original, original[1:]))
        if not wired or (original and original[-1].next is not None) or pairs_of(original) != pairs:
            return "the original list was changed"
        return pairs_of(copy)

    def same(name, pairs):
        check(name, copied, pairs, pairs)

    same("example: random points back", [[4, None], [9, 0]])
    same("empty list", [])
    same("one node pointing to itself", [[1, 0]])
    same("one node with no random", [[-10_000, None]])
    same("random points forward and backward", [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]])
    same("repeated values", [[3, 2], [3, 0], [3, 1]])
    same("every random points to the tail", [[1, 2], [2, 2], [10_000, 2]])
    same("1000 nodes", [[i % 5, 999 - i] for i in range(1000)])


run_problem(tests, copy_random_list)
