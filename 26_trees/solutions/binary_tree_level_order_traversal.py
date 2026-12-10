"""
Binary Tree Level Order Traversal: worked solution

Idea: hold all the nodes of the current level in a list. Record their values,
then build the list of their children, which is the next level.

Time: O(n). Space: O(n).

Usual mistake: returning `[[]]` for an empty tree, or mixing two levels because
children are added to the same queue you are still counting through.
"""
from toolkit import TreeNode


def level_order(root: TreeNode | None) -> list[list[int]]:
    level = [root] if root else []
    out = []
    while level:
        out.append([node.val for node in level])
        level = [child for node in level for child in (node.left, node.right) if child]
    return out
