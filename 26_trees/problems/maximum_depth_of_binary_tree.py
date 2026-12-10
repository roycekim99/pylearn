"""
Maximum Depth of Binary Tree (LeetCode 104)
Pattern: Trees

You get `root`, the top node of a binary tree. Return the number of nodes on
the longest path from the root down to a leaf (a node with no children). An
empty tree has depth 0.

A tree is written as a list in level order, with None for a missing child.

Examples:
    [3, 9, 20, None, None, 15, 7]   ->  3
    [1, None, 2]                    ->  2

Constraints:
    0 <= number of nodes <= 10_000
    -100 <= node.val <= 100
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_depth(root: TreeNode | None) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return solve(build_tree(values))

    check("example: deeper on the right", run, 3, [3, 9, 20, None, None, 15, 7])
    check("example: only a right child", run, 2, [1, None, 2])
    check("empty tree", run, 0, [])
    check("one node with value 0", run, 1, [0])
    check("deeper on the left", run, 4, [1, 2, 3, 4, None, None, None, 5])
    check("a full tree of seven nodes", run, 3, [1, 2, 3, 4, 5, 6, 7])
    chain = [1] + [v for _ in range(499) for v in (None, 1)]
    check("a chain of 500 nodes", run, 500, chain)


run_problem(tests, max_depth)
