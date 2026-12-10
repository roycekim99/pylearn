"""
Diameter of Binary Tree (LeetCode 543)
Pattern: Trees

You get the root of a binary tree. The diameter is the number of edges on the
longest path between any two nodes. The path does not have to go through the
root. Return the diameter.

The tests write a tree level by level, with None for a missing child.

Examples:
    [1, 2, 3]   ->  2    (2 - 1 - 3)
    [1]         ->  0

Constraints:
    1 <= number of nodes <= 10_000
    -100 <= node.val <= 100
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def diameter_of_binary_tree(root: TreeNode) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return solve(build_tree(values))

    check("example: through the root", run, 2, [1, 2, 3])
    check("example: one node", run, 0, [1])
    check("two nodes", run, 1, [1, 2])
    check("longer path on one side of the root", run, 3, [1, 2, 3, 4, 5])
    check("longest path skips the root", run, 4,
          [1, 2, None, 3, 4, 5, None, None, 6])
    check("a straight chain", run, 3, [1, None, 2, None, 3, None, 4])
    check("negative values do not matter, edges do", run, 2, [-100, -100, -100])
    check("full tree of 1023 nodes", run, 18, [0] * 1023)


run_problem(tests, diameter_of_binary_tree)
