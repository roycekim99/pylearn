"""
Remove Nth Node From End of List (LeetCode 19)
Pattern: Linked list

You get `head`, the first node of a linked list, and a number `n`. Delete the
node that is `n` places from the end (`n = 1` is the last node) and return the
first node of what is left. If nothing is left, return `None`.

Examples:
    1 -> 2 -> 3 -> 4 -> 5, n = 2   ->  1 -> 2 -> 3 -> 5
    1, n = 1                       ->  (empty)

Constraints:
    1 <= number of nodes <= 30
    0 <= node.val <= 100
    1 <= n <= number of nodes
"""
from toolkit import ListNode, build_list, check, list_to_py, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values, n):
        return list_to_py(solve(build_list(values), n))

    check("example: second from the end", run, [1, 2, 3, 5], [1, 2, 3, 4, 5], 2)
    check("the only node", run, [], [1], 1)
    check("the last node", run, [1], [1, 2], 1)
    check("the first of two nodes", run, [2], [1, 2], 2)
    check("the first of many nodes", run, [2, 3, 4], [1, 2, 3, 4], 4)
    check("only one of several equal values goes", run, [7, 7, 0, 7], [7, 7, 7, 0, 7], 3)
    longest = list(range(30))
    check("middle of the longest list", run, longest[:15] + longest[16:], longest, 15)


run_problem(tests, remove_nth_from_end)
