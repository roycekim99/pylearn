"""
Same Tree: worked solution

Idea: two trees match when both are empty, or when the root values are equal
and the left subtrees match and the right subtrees match.

Time: O(n). Space: O(height).

Usual mistake: collecting the values of each tree into a list and comparing the
lists without recording the missing children. Different shapes can give the
same list of values.
"""
from toolkit import TreeNode


def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    if p is None or q is None:
        return p is q
    return (p.val == q.val
            and is_same_tree(p.left, q.left)
            and is_same_tree(p.right, q.right))
