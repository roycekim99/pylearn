"""
Subtree of Another Tree: worked solution

Idea: at every node of `root`, ask whether the tree starting there is the same
as `sub_root`. The "same tree" question is its own small recursive function.

Time: O(n * m). Space: O(height). With at most 2,000 and 1,000 nodes this is
fast enough.

Usual mistake: stopping at the first node whose value matches. Also, turning
both trees into strings without separators and null markers makes 12 look like
it contains 2.
"""
from toolkit import TreeNode


def is_subtree(root: TreeNode | None, sub_root: TreeNode | None) -> bool:
    def same(a, b):
        if a is None or b is None:
            return a is b
        return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            if same(node, sub_root):
                return True
            stack += (node.left, node.right)
    return False
