"""
Construct Binary Tree from Preorder and Inorder Traversal (LeetCode 105)
Pattern: Trees

Two walks over the same binary tree are given as lists of values:

    preorder: the node, then its left subtree, then its right subtree
    inorder:  the left subtree, then the node, then its right subtree

Rebuild the tree and return its root. All values are different, so there is
only one tree that fits.

Examples (the answer is written in level order, None for a missing child):
    preorder = [3, 9, 20, 15, 7], inorder = [9, 3, 15, 20, 7]
        ->  [3, 9, 20, None, None, 15, 7]
    preorder = [-1], inorder = [-1]   ->  [-1]

Constraints:
    1 <= len(preorder) <= 3_000
    len(inorder) == len(preorder)
    -3_000 <= preorder[i], inorder[i] <= 3_000
    all values are different, and both lists describe the same tree
"""
from toolkit import TreeNode, check, run_problem, todo, tree_to_list


# --- YOUR CODE -------------------------------------------------------------

def build_from_traversals(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(preorder, inorder):
        return tree_to_list(solve(list(preorder), list(inorder)))

    check("example: three levels", run, [3, 9, 20, None, None, 15, 7],
          [3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    check("example: one node", run, [-1], [-1], [-1])
    check("two nodes, child on the left", run, [1, 2], [1, 2], [2, 1])
    check("two nodes, child on the right", run, [1, None, 2], [1, 2], [1, 2])
    check("a left chain", run, [3, 2, None, 1], [3, 2, 1], [1, 2, 3])
    check("a zigzag", run, [1, 2, None, None, 3, 4], [1, 2, 3, 4], [2, 4, 3, 1])
    check("a full tree with values at the limits", run, [0, -3000, 3000, -2, -1, 1, 2],
          [0, -3000, -2, -1, 3000, 1, 2], [-2, -3000, -1, 0, 1, 3000, 2])

    level = [(i * 7919) % 4001 - 2000 for i in range(2047)]   # a full tree, 11 levels

    def walk(i, order):
        if i < len(level):
            if order == "pre":
                yield level[i]
            yield from walk(2 * i + 1, order)
            if order == "in":
                yield level[i]
            yield from walk(2 * i + 2, order)

    check("a full tree of 2,047 nodes", run, level, list(walk(0, "pre")), list(walk(0, "in")))


run_problem(tests, build_from_traversals)
