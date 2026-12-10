"""
Invert Binary Tree: worked solution

Idea: swap the two children of the root, then do the same inside each child.
The function calling itself on a smaller tree is called recursion.

Time: O(n). Space: O(height) for the call stack.

Usual mistake: assigning `root.left = invert(root.right)` and then
`root.right = invert(root.left)`. By the second line `root.left` is already the
new one. Swap both in one statement.
"""
from toolkit import TreeNode


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
