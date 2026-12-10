"""
Binary Tree Right Side View (LeetCode 199)
Pattern: Trees

You get the root of a binary tree. Look at the tree from its right side and
return the values of the nodes you can see, from top to bottom. That is the
rightmost node of every level.

The tests write a tree level by level, with None for a missing child.

Examples:
    [1, 2, 3]        ->  [1, 3]
    [1, 2, 3, 4]     ->  [1, 3, 4]

Constraints:
    0 <= number of nodes <= 100
    -100 <= node.val <= 100
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def right_side_view(root: TreeNode | None) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        return list(solve(build_tree(values)))

    check("example: right children visible", run, [1, 3], [1, 2, 3])
    check("example: a left node shows below", run, [1, 3, 4], [1, 2, 3, 4])
    check("empty tree", run, [], [])
    check("one node", run, [-100], [-100])
    check("only left children", run, [1, 2, 3], [1, 2, None, 3])
    check("left subtree is deeper than the right", run, [1, 3, 5, 7],
          [1, 2, 3, 4, 5, None, None, 7])
    check("rightmost node sits under the left subtree", run, [1, 3, 5],
          [1, 2, 3, None, 5])
    check("repeated and negative values", run, [0, -1, -1], [0, -1, -1, -1])


run_problem(tests, right_side_view)
