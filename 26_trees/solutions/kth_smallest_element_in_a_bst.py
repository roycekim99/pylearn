"""
Kth Smallest Element in a BST: worked solution

Idea: in a search tree, visiting left subtree, node, right subtree (this is
called an in-order walk) gives the values from small to large. Count nodes as
you visit them and stop at the k-th. A stack replaces recursion.

Time: O(height + k). Space: O(height).

Usual mistake: counting from 0, or walking the tree level by level, which does
not give sorted order.
"""
from toolkit import TreeNode


def kth_smallest(root: TreeNode | None, k: int) -> int:
    stack: list[TreeNode] = []
    node = root
    while True:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
