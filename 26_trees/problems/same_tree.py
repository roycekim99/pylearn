"""
Same Tree (LeetCode 100)
Pattern: Trees

You get the roots `p` and `q` of two binary trees. Return True if the trees
have the same shape and the same value in every position, otherwise False.

A tree is written as a list in level order, with None for a missing child.

Examples:
    [1, 2, 3]  and  [1, 2, 3]      ->  True
    [1, 2]     and  [1, None, 2]   ->  False

Constraints:
    0 <= number of nodes in each tree <= 100
    -10_000 <= node.val <= 10_000
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(a, b):
        return solve(build_tree(a), build_tree(b))

    check("example: equal trees", run, True, [1, 2, 3], [1, 2, 3])
    check("example: child on the other side", run, False, [1, 2], [1, None, 2])
    check("example: children swapped", run, False, [1, 2, 1], [1, 1, 2])
    check("both empty", run, True, [], [])
    check("only the first is empty", run, False, [], [0])
    check("only the second is empty", run, False, [0], [])
    check("one tree has an extra node at the bottom", run, False, [1, 2, 3], [1, 2, 3, 4])
    check("difference only in a deep leaf", run, False,
          [5, 4, 6, 3, None, None, 10_000], [5, 4, 6, 3, None, None, -10_000])
    check("same values in order, different shape", run, False, [2, 1], [1, None, 2])


run_problem(tests, is_same_tree)
