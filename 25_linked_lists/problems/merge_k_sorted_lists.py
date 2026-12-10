"""
Merge k Sorted Lists (LeetCode 23)
Pattern: Linked list

You get `lists`, a Python list holding the first nodes of `k` linked lists.
Each linked list is sorted from small to large. Join all of them into one
sorted linked list and return its first node. Some entries may be `None`, and
`k` may be 0.

Examples:
    [1->4->5, 1->3->4, 2->6]   ->  1->1->2->3->4->4->5->6
    []                         ->  (empty)

Constraints:
    0 <= k <= 10_000
    0 <= len(each list) <= 500
    -10_000 <= node.val <= 10_000
    each list is sorted in ascending order
    total number of nodes <= 10_000
"""
from toolkit import ListNode, build_list, check, check_fast, list_to_py, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(groups):
        return list_to_py(solve([build_list(g) for g in groups]))

    check("example: three lists", run, [1, 1, 2, 3, 4, 4, 5, 6],
          [[1, 4, 5], [1, 3, 4], [2, 6]])
    check("no lists at all", run, [], [])
    check("one empty list", run, [], [[]])
    check("empty lists mixed with others", run, [-1, 2], [[], [2], [], [-1], []])
    check("a single list", run, [1, 2, 3], [[1, 2, 3]])
    check("equal values at the front of several lists", run, [0, 0, 0, 0, 1],
          [[0, 1], [0], [0, 0]])
    check("values at the limits", run, [-10_000, -10_000, 10_000],
          [[-10_000, 10_000], [-10_000]])
    many = list(range(-5000, 5000))
    check_fast("10,000 lists of one node each", run, many, [[v] for v in many])


run_problem(tests, merge_k_lists)
