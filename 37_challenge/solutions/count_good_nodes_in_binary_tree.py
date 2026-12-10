"""
Count Good Nodes in Binary Tree: worked solution

Idea: walk down the tree and carry the largest value seen on the way. A node is
good when its value is at least that large. A list used as a stack holds the
pairs, so a very deep tree does not hit Python's recursion limit.

Time: O(n). Space: O(n).

Usual mistake: comparing a node with its parent only. Another one is starting
the maximum at 0, which fails when all values are negative.
"""
from toolkit import TreeNode


def good_nodes(root: TreeNode) -> int:
    count = 0
    stack = [(root, root.val)]
    while stack:
        node, largest = stack.pop()
        if node.val >= largest:
            count += 1
            largest = node.val
        for child in (node.left, node.right):
            if child:
                stack.append((child, largest))
    return count
