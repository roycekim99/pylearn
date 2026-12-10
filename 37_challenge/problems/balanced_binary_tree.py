"""
Balanced Binary Tree (LeetCode 110)
Pattern: Trees

You get the root of a binary tree. The tree is balanced if, at every node, the
heights of the left and right subtrees differ by at most 1. Return True or
False.

The tests write a tree level by level, with None for a missing child.

Examples:
    [1, 2, 3, 4]              ->  True
    [1, 2, None, 3]           ->  False

Constraints:
    0 <= number of nodes <= 5000
    -10_000 <= node.val <= 10_000
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_balanced(root: TreeNode | None) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return solve(build_tree(values))

    check("example: one extra level on the left", run, True, [1, 2, 3, 4])
    check("example: left chain", run, False, [1, 2, None, 3])
    check("empty tree", run, True, [])
    check("one node", run, True, [-10_000])
    check("right chain", run, False, [1, None, 2, None, 3])
    check("root looks even but both sides are chains", run, False,
          [1, 2, 2, 3, None, None, 3, 4, None, None, 4])
    check("unbalanced deep inside a tree of good height", run, False,
          [1, 2, 3, 4, 5, 6, 7, 8, None, None, None, None, None, None, None, 9])
    check("heights differ by one in several places", run, True,
          [1, 2, 3, 4, 5, 6, None, 8])
    check("full tree of 1023 nodes", run, True, [0] * 1023)


run_problem(tests, is_balanced)
