"""
Merge Two Sorted Lists (LeetCode 21)
Pattern: Linked list

You get the first nodes of two linked lists, `list1` and `list2`. Each list is
already sorted from small to large. Join them into one sorted list and return
its first node. Either list may be empty (`None`).

Examples:
    1 -> 3 -> 5  and  2 -> 4   ->  1 -> 2 -> 3 -> 4 -> 5
    (empty)      and  0        ->  0

Constraints:
    0 <= number of nodes in each list <= 50
    -100 <= node.val <= 100
    both lists are sorted in non-decreasing order
"""
from toolkit import ListNode, build_list, check, list_to_py, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def merge_two_lists(list1: ListNode | None,
                    list2: ListNode | None) -> ListNode | None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(a, b):
        return list_to_py(solve(build_list(a), build_list(b)))

    check("example: values take turns", run, [1, 1, 2, 3, 4, 4], [1, 2, 4], [1, 3, 4])
    check("both empty", run, [], [], [])
    check("first empty", run, [0], [], [0])
    check("second empty", run, [1, 2], [1, 2], [])
    check("every value of the second is smaller", run, [1, 2, 8, 9], [8, 9], [1, 2])
    check("one list has a long tail", run, [1, 2, 3, 4, 5], [2], [1, 3, 4, 5])
    check("the same value everywhere", run, [5, 5, 5, 5], [5, 5], [5, 5])
    check("negative values at the limits", run, [-100, -3, 0, 100], [-100, 100], [-3, 0])
    evens, odds = list(range(-50, 50, 2)), list(range(-49, 50, 2))
    check("two lists of the largest size", run, list(range(-50, 50)), evens, odds)


run_problem(tests, merge_two_lists)
