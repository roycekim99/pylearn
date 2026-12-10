"""
Binary Tree Level Order Traversal (LeetCode 102)
Pattern: Trees

You get `root`, the top node of a binary tree. Return its values level by
level, as a list of lists: first the root, then the nodes one step down, and so
on. Inside a level, go from left to right. An empty tree gives [].

A tree is written as a list in level order, with None for a missing child.

Examples:
    [3, 9, 20, None, None, 15, 7]   ->  [[3], [9, 20], [15, 7]]
    [1]                             ->  [[1]]

Constraints:
    0 <= number of nodes <= 2_000
    -1_000 <= node.val <= 1_000
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def level_order(root: TreeNode | None) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return solve(build_tree(values))

    check("example: three levels", run, [[3], [9, 20], [15, 7]], [3, 9, 20, None, None, 15, 7])
    check("empty tree", run, [], [])
    check("one node", run, [[1]], [1])
    check("zero is a real value", run, [[0], [0, 0]], [0, 0, 0])
    check("a level with gaps keeps left to right order", run, [[1], [2, 3], [4, 5]],
          [1, 2, 3, None, 4, 5])
    check("left subtree goes deeper than the right", run, [[1], [2, 3], [4], [5]],
          [1, 2, 3, None, 4, None, None, 5])
    check("values at the limits", run, [[-1000], [1000]], [-1000, None, 1000])


run_problem(tests, level_order)
