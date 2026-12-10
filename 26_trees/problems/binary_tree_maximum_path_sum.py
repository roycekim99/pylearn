"""
Binary Tree Maximum Path Sum (LeetCode 124)
Pattern: Trees

You get the root of a binary tree. A path is a chain of nodes joined by
parent-child links, using each node at most once. It can start and end anywhere
and does not have to pass through the root. It needs at least one node.

Return the largest sum of values that any path has.

A tree is written as a list in level order, with None for a missing child.

Examples:
    [1, 2, 3]                          ->  6
    [-10, 9, 20, None, None, 15, 7]    ->  42   (15, 20, 7)

Constraints:
    1 <= number of nodes <= 30_000
    -1_000 <= node.val <= 1_000
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_path_sum(root: TreeNode | None) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return solve(build_tree(values))

    check("example: through the root", run, 6, [1, 2, 3])
    check("example: below the root", run, 42, [-10, 9, 20, None, None, 15, 7])
    check("one negative node", run, -3, [-3])
    check("all negative picks the largest single node", run, -1, [-2, -1, -5])
    check("a negative child is left out", run, 2, [2, -1])
    check("a path cannot fork and also go up", run, 9, [1, 2, None, 3, 4])
    check("worth crossing a negative node", run, 25, [-5, 10, 20])
    check("best path is a fork deep on one side", run, 60, [-50, 10, 1, 20, 30])
    check("a long winding path", run, 48, [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    chain = [1000] + [v for _ in range(499) for v in (None, 1000)]
    check("a chain of 500 nodes with the largest value", run, 500_000, chain)


run_problem(tests, max_path_sum)
