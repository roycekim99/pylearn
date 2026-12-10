"""
Linked List Cycle (LeetCode 141)
Pattern: Linked list

You get `head`, the first node of a linked list. Return True if following
`next` ever brings you back to a node you already visited, and False if you
reach the end (`None`).

Two different nodes may hold the same value. A cycle is about reaching the same
node again.

Examples:
    3 -> 2 -> 0 -> -4, and -4 links back to the node holding 2   ->  True
    1 -> 2, no link back                                         ->  False

Constraints:
    0 <= number of nodes <= 10_000
    -100_000 <= node.val <= 100_000
"""
from toolkit import ListNode, build_list, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def has_cycle(head: ListNode | None) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values, cycle_at):
        # cycle_at is the index the last node links back to, or -1 for no link.
        return solve(build_list(values, cycle_at))

    check("example: tail links to the second node", run, True, [3, 2, 0, -4], 1)
    check("example: two nodes in a loop", run, True, [1, 2], 0)
    check("empty list", run, False, [], -1)
    check("one node, no link", run, False, [1], -1)
    check("one node that links to itself", run, True, [1], 0)
    check("repeated values without a cycle", run, False, [4, 4, 4, 4], -1)
    check("tail links to itself after a long run", run, True, list(range(50)), 49)
    check("longest list without a cycle", run, False, list(range(10_000)), -1)
    check("longest list with a cycle in the middle", run, True, list(range(10_000)), 5000)


run_problem(tests, has_cycle)
