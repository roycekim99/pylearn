"""
Count Good Nodes in Binary Tree (LeetCode 1448)
Pattern: Trees

You get the root of a binary tree. A node is good if no node on the path from
the root down to it has a larger value. The root is always good. Return the
number of good nodes.

The tests write a tree level by level, with None for a missing child.

Examples:
    [5, 3, 8]        ->  2    (5 and 8)
    [2, 2, 2]        ->  3    (an equal value does not block a node)

Constraints:
    1 <= number of nodes <= 100_000
    -10_000 <= node.val <= 10_000
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def good_nodes(root: TreeNode) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return solve(build_tree(values))

    check("example: one child blocked", run, 2, [5, 3, 8])
    check("example: equal values count", run, 3, [2, 2, 2])
    check("one node", run, 1, [-10_000])
    check("all negative", run, 2, [-5, -9, -2])
    check("compared with the whole path, not only the parent", run, 1, [9, 1, None, 5])
    check("a large value on one branch does not affect the other", run, 3,
          [3, 9, 4, 1, None, 1, 2])
    check("mixed tree", run, 4, [3, 1, 4, 3, None, 1, 5])
    check("full tree of 1023 equal nodes", run, 1023, [7] * 1023)


run_problem(tests, good_nodes)
