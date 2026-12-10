"""
Subtree of Another Tree (LeetCode 572)
Pattern: Trees

You get the roots of two binary trees, `root` and `sub_root`. Return True if
some node in `root`, taken together with everything below it, has the same
shape and values as the whole of `sub_root`. Otherwise return False.

A tree is written as a list in level order, with None for a missing child.

Examples:
    root = [3, 4, 5, 1, 2], sub_root = [4, 1, 2]                          ->  True
    root = [3, 4, 5, 1, 2, None, None, None, None, 0], sub_root = [4, 1, 2]
        ->  False, because the node 2 has an extra child in root

Constraints:
    1 <= number of nodes in root <= 2_000
    1 <= number of nodes in sub_root <= 1_000
    -10_000 <= node.val <= 10_000
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_subtree(root: TreeNode | None, sub_root: TreeNode | None) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(a, b):
        return solve(build_tree(a), build_tree(b))

    check("example: found below the root", run, True, [3, 4, 5, 1, 2], [4, 1, 2])
    check("example: extra child below the match", run, False,
          [3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2])
    check("the whole tree is the match", run, True, [1, 2, 3], [1, 2, 3])
    check("single leaf match", run, True, [1, 2, 3], [3])
    check("single node that is not a leaf", run, False, [1, 2, 3], [1])
    check("sub_root larger than root", run, False, [1], [1, 2])
    check("12 is not the same as 2", run, False, [12], [2])
    check("negative 2 is not the same as 2", run, False, [1, -2], [2])
    check("first node with that value fails, a later one matches", run, True,
          [1, 1, None, 1, None, 2], [1, 1, None, 2])
    check("same values, mirrored shape", run, False, [5, 4, 1, 2], [4, None, 2])


run_problem(tests, is_subtree)
