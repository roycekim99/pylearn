"""
Lowest Common Ancestor of a Binary Search Tree: worked solution

Idea: start at the root. If both values are smaller than the current node, go
left. If both are larger, go right. Otherwise the two split here (or one of
them is this node), and this is the answer.

Time: O(height). Space: O(1).

Usual mistake: assuming `p` is the smaller one, or forgetting that the current
node can be `p` or `q` itself.
"""
from toolkit import TreeNode


def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    low, high = sorted((p.val, q.val))
    while True:
        if high < root.val:
            root = root.left
        elif low > root.val:
            root = root.right
        else:
            return root
