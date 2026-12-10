"""
Kth Smallest Element in a BST (LeetCode 230)
Pattern: Trees

You get the root of a binary search tree and a number `k`. Return the k-th
smallest value in the tree, counting from 1.

A tree is written as a list in level order, with None for a missing child.

Examples:
    root = [3, 1, 4, None, 2], k = 1               ->  1
    root = [5, 3, 6, 2, 4, None, None, 1], k = 3   ->  3

Constraints:
    1 <= number of nodes <= 10_000
    1 <= k <= number of nodes
    0 <= node.val <= 10_000
    all values are different
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def kth_smallest(root: TreeNode | None, k: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values, k):
        return solve(build_tree(values), k)

    tree = [5, 3, 6, 2, 4, None, None, 1]
    check("example: smallest value", run, 1, [3, 1, 4, None, 2], 1)
    check("example: third smallest", run, 3, tree, 3)
    check("k equals the number of nodes", run, 6, tree, 6)
    check("the answer is the root", run, 5, tree, 5)
    check("the answer is just above a left subtree", run, 4, tree, 4)
    check("one node with value 0", run, 0, [0], 1)
    check("the answer is in the right subtree", run, 15, [10, 5, 20, None, None, 15, 30], 3)
    chain = [1] + [v for i in range(2, 501) for v in (None, i)]
    check("a chain of 500 nodes", run, 499, chain, 499)


run_problem(tests, kth_smallest)
