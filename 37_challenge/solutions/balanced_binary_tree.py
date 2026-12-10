"""
Balanced Binary Tree: worked solution

Idea: compute the height of each subtree once, from the bottom up. Return -1 as
soon as any subtree is out of balance and pass that value up to the root.

Time: O(n). Space: O(h), where h is the height. The recursion stops at depth h,
and this version also stops early once a depth shows the tree cannot be
balanced.

Usual mistake: comparing the two heights at the root only. Calling a separate
height function at every node works but repeats the same work.
"""
from toolkit import TreeNode


def is_balanced(root: TreeNode | None) -> bool:
    def height(node: TreeNode | None, depth: int) -> int:
        if node is None:
            return 0
        if depth > 100:  # a balanced tree of 5000 nodes is far shallower
            return -1
        left = height(node.left, depth + 1)
        right = height(node.right, depth + 1)
        if left < 0 or right < 0 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return height(root, 0) >= 0
