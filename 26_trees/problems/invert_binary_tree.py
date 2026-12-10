"""
Invert Binary Tree (LeetCode 226)
Pattern: Trees

You get `root`, the top node of a binary tree. Mirror the tree: at every node
the left and right children trade places. Return the root.

A tree is written as a list in level order, with None for a missing child.

Examples:
    [4, 2, 7, 1, 3, 6, 9]   ->  [4, 7, 2, 9, 6, 3, 1]
    []                      ->  []

Constraints:
    0 <= number of nodes <= 100
    -100 <= node.val <= 100
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo, tree_to_list


# --- YOUR CODE -------------------------------------------------------------

def invert_tree(root: TreeNode | None) -> TreeNode | None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return tree_to_list(solve(build_tree(values)))

    check("example: three full levels", run, [4, 7, 2, 9, 6, 3, 1], [4, 2, 7, 1, 3, 6, 9])
    check("example: three nodes", run, [2, 3, 1], [2, 1, 3])
    check("empty tree", run, [], [])
    check("one node", run, [1], [1])
    check("only a left child", run, [1, None, 2], [1, 2])
    check("a missing child deeper down", run, [1, 3, 2, None, None, None, 4],
          [1, 2, 3, 4])
    check("negative and repeated values", run, [-100, 100, -100, None, None, None, 0],
          [-100, -100, 100, 0])


run_problem(tests, invert_tree)
