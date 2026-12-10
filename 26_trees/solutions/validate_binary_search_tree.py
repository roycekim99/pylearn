"""
Validate Binary Search Tree: worked solution

Idea: every node has to fit inside a range that its ancestors set. Going left
lowers the upper end to the current value, going right raises the lower end.
Start with minus and plus infinity.

Time: O(n). Space: O(height).

Usual mistake: only comparing each node with its two children. A grandchild can
still be on the wrong side of the root. Using the integer limits as the
starting bounds also rejects valid values.
"""
from math import inf

from toolkit import TreeNode


def is_valid_bst(root: TreeNode | None) -> bool:
    stack = [(root, -inf, inf)]
    while stack:
        node, low, high = stack.pop()
        if node:
            if not low < node.val < high:
                return False
            stack.append((node.left, low, node.val))
            stack.append((node.right, node.val, high))
    return True
