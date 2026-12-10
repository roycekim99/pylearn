"""
Validate Binary Search Tree (LeetCode 98)
Pattern: Trees

You get the root of a binary tree. Return True if it is a valid binary search
tree: for every node, all values in its left subtree are strictly smaller than
it, all values in its right subtree are strictly larger, and both subtrees are
binary search trees too.

A tree is written as a list in level order, with None for a missing child.

Examples:
    [2, 1, 3]                     ->  True
    [5, 1, 4, None, None, 3, 6]   ->  False

Constraints:
    1 <= number of nodes <= 10_000
    -2**31 <= node.val <= 2**31 - 1
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_valid_bst(root: TreeNode | None) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return solve(build_tree(values))

    check("example: a valid tree", run, True, [2, 1, 3])
    check("example: right child smaller than the root", run, False,
          [5, 1, 4, None, None, 3, 6])
    check("a grandchild on the right breaks the root's rule", run, False,
          [5, 4, 6, None, None, 3, 7])
    check("a grandchild on the left breaks the root's rule", run, False,
          [10, 5, 15, None, 12])
    check("equal value on the left", run, False, [2, 2, 3])
    check("equal value on the right", run, False, [1, None, 1])
    check("one node with the smallest value", run, True, [-2**31])
    check("one node with the largest value", run, True, [2**31 - 1])
    check("both limits in one tree", run, True, [-2**31, None, 2**31 - 1])
    check("a valid tree with several levels", run, True, [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13])


run_problem(tests, is_valid_bst)
