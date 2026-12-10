"""
Maximum Depth of Binary Tree: worked solution

Idea: the depth of a tree is 1 plus the larger depth of its two subtrees. An
empty tree is 0. This version walks the tree one level at a time and counts the
levels, so a very tall tree cannot hit Python's recursion limit.

Time: O(n). Space: O(n).

Usual mistake: returning 1 for an empty tree, or counting links instead of
nodes. The recursive one-liner is fine for balanced trees, but a chain of
10,000 nodes is too deep for it.
"""
from toolkit import TreeNode


def max_depth(root: TreeNode | None) -> int:
    level = [root] if root else []
    depth = 0
    while level:
        depth += 1
        level = [child for node in level for child in (node.left, node.right) if child]
    return depth
