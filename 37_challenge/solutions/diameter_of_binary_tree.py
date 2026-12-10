"""
Diameter of Binary Tree: worked solution

Idea: for each node, the longest path that turns there has as many edges as the
left height plus the right height. Compute heights from the bottom up and keep
the best sum. This version uses its own stack, so a very deep tree does not hit
Python's recursion limit.

Time: O(n). Space: O(n).

Usual mistake: only adding the two heights at the root. Another one is counting
nodes when the question asks for edges.
"""
from toolkit import TreeNode


def diameter_of_binary_tree(root: TreeNode) -> int:
    height = {None: 0}
    best = 0
    stack = [(root, False)]
    while stack:
        node, children_done = stack.pop()
        if node is None:
            continue
        if children_done:
            left, right = height[node.left], height[node.right]
            best = max(best, left + right)
            height[node] = 1 + max(left, right)
        else:
            stack += [(node, True), (node.left, False), (node.right, False)]
    return best
