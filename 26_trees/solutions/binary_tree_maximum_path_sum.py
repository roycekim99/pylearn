"""
Binary Tree Maximum Path Sum: worked solution

Idea: work from the leaves up. For each node, find the best path that starts
there and goes down one side only; that is what its parent can extend. A side
with a negative total is dropped (count it as 0). Separately, check the path
that joins both sides at this node and keep the best one seen.

Time: O(n). Space: O(n).

Usual mistake: returning both sides to the parent, which makes a forked shape
that is not a path. Starting the best at 0 is also wrong when every value is
negative. The tree can be 30,000 levels tall, so this version avoids recursion.
"""
from toolkit import TreeNode


def max_path_sum(root: TreeNode) -> int:
    order = [root]
    for node in order:                   # parents always come before children
        order.extend(child for child in (node.left, node.right) if child)

    down: dict[TreeNode | None, int] = {None: 0}
    best = root.val
    for node in reversed(order):
        left = max(down[node.left], 0)
        right = max(down[node.right], 0)
        best = max(best, node.val + left + right)
        down[node] = node.val + max(left, right)
    return best
