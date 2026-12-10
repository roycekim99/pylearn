"""
Reverse Linked List (LeetCode 206)
Pattern: Linked list

You get `head`, the first node of a singly linked list (each node has `val`
and `next`). Turn the list around so the last node comes first, and return the
new first node. An empty list is `None`.

Examples:
    1 -> 2 -> 3   ->  3 -> 2 -> 1
    (empty)       ->  (empty)

Constraints:
    0 <= number of nodes <= 5_000
    -5_000 <= node.val <= 5_000
"""
from toolkit import ListNode, build_list, check, list_to_py, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def reverse_list(head: ListNode | None) -> ListNode | None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return list_to_py(solve(build_list(values)))

    check("example: five nodes", run, [5, 4, 3, 2, 1], [1, 2, 3, 4, 5])
    check("two nodes", run, [2, 1], [1, 2])
    check("empty list", run, [], [])
    check("one node", run, [7], [7])
    check("repeated and negative values", run, [3, -1, 3, 0, -1], [-1, 0, 3, -1, 3])
    check("values at the limits", run, [-5000, 5000], [5000, -5000])
    long = list(range(5000))
    check("longest list (too deep for plain recursion in Python)", run, long[::-1], long)


run_problem(tests, reverse_list)
