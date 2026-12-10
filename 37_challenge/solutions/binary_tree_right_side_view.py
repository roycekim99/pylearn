"""
Binary Tree Right Side View: worked solution

Idea: go through the tree one level at a time. The last node of each level is
the one you see.

Time: O(n). Space: O(n).

Usual mistake: following only right children from the root. A deeper node in
the left subtree is visible when nothing on the right reaches that level.
"""
from toolkit import TreeNode


def right_side_view(root: TreeNode | None) -> list[int]:
    view: list[int] = []
    level = [root] if root else []
    while level:
        view.append(level[-1].val)
        level = [child for node in level for child in (node.left, node.right) if child]
    return view
