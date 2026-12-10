"""
Construct Binary Tree from Preorder and Inorder Traversal: worked solution

Idea: the first value in `preorder` is the root. Find it in `inorder`:
everything to its left belongs to the left subtree, everything to its right to
the right subtree. Repeat for each side. A dict from value to inorder position
avoids searching the list each time.

Time: O(n). Space: O(n).

Usual mistake: building the right subtree first. The preorder values are used
up in order, so the whole left subtree comes before the right one. Recursion
can reach 3,000 levels here, so this version uses a stack.
"""
from toolkit import TreeNode


def build_from_traversals(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    position = {value: i for i, value in enumerate(inorder)}
    root = TreeNode(preorder[0])
    stack = [root]                       # the path whose right side is still open
    for value in preorder[1:]:
        node = TreeNode(value)
        if position[value] < position[stack[-1].val]:
            stack[-1].left = node
        else:
            while stack and position[stack[-1].val] < position[value]:
                parent = stack.pop()
            parent.right = node
        stack.append(node)
    return root
