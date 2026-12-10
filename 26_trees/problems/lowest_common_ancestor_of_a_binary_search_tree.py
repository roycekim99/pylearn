"""
Lowest Common Ancestor of a Binary Search Tree (LeetCode 235)
Pattern: Trees

You get the root of a binary search tree (everything in a node's left subtree
is smaller than it, everything in the right subtree is larger) and two of its
nodes, `p` and `q`. Return the lowest node that has both `p` and `q` below it.
A node counts as being below itself, so the answer can be `p` or `q`.

Return the node from the tree, not its value. A tree is written as a list in
level order, with None for a missing child.

Examples, with root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]:
    p = 2, q = 8   ->  the node 6
    p = 2, q = 4   ->  the node 2

Constraints:
    2 <= number of nodes <= 100_000
    -1_000_000_000 <= node.val <= 1_000_000_000
    all values are different
    p != q, and both are in the tree
"""
from toolkit import TreeNode, build_tree, check, find_node, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values, a, b):
        root = build_tree(values)
        node = solve(root, find_node(root, a), find_node(root, b))
        if node is None or find_node(root, node.val) is not node:
            return "not a node from the tree"
        return node.val

    big = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
    check("example: p and q on different sides of the root", run, 6, big, 2, 8)
    check("example: one node is the ancestor of the other", run, 2, big, 2, 4)
    check("the same, with p below q", run, 2, big, 4, 2)
    check("both deep in the left subtree", run, 4, big, 3, 5)
    check("both in the right subtree, larger one first", run, 8, big, 9, 7)
    check("different depths", run, 2, big, 0, 5)
    check("smallest tree", run, 2, [2, 1], 2, 1)
    check("values at the limits", run, 0, [0, -10**9, 10**9], 10**9, -10**9)
    check("negative values", run, -20, [-10, -20, -5, -30, -15], -15, -30)


run_problem(tests, lowest_common_ancestor)
