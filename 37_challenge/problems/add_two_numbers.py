"""
Add Two Numbers (LeetCode 2)
Pattern: Linked list

Two non-negative whole numbers are stored as linked lists of digits, with the
ones digit first. So 342 is 2 -> 4 -> 3. Add the two numbers and return the sum
as a linked list in the same format.

Examples:
    1 -> 2  plus  3 -> 4     ->  4 -> 6          (21 + 43 = 64)
    5  plus  5               ->  0 -> 1          (5 + 5 = 10)

Constraints:
    each list has 1 to 100 nodes
    0 <= node.val <= 9
    no number has extra leading zeros (the number 0 is a single node)
"""
from toolkit import ListNode, build_list, check, list_to_py, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def add_two_numbers(l1: ListNode, l2: ListNode) -> ListNode:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(a, b):
        return list_to_py(solve(build_list(a), build_list(b)), limit=200)

    check("example: no carry", run, [4, 6], [1, 2], [3, 4])
    check("example: carry makes a new digit", run, [0, 1], [5], [5])
    check("carry in the middle", run, [7, 0, 8], [2, 4, 3], [5, 6, 4])
    check("zero plus zero", run, [0], [0], [0])
    check("first list shorter", run, [0, 0, 1], [1], [9, 9])
    check("second list shorter", run, [0, 0, 1], [9, 9], [1])
    check("carry runs through the longer list", run,
          [8, 9, 9, 9, 0, 0, 0, 1], [9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9])
    check("100 digits, too big for 64 bits", run, [8] + [9] * 99 + [1], [9] * 100, [9] * 100)


run_problem(tests, add_two_numbers)
