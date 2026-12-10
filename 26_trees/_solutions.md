# Solutions: 26 trees

Try for 15 minutes before you look.

## 01_walking_trees.py

```python
def ex_tree_sum(root: Node | None) -> int:
    if root is None:
        return 0
    return root.val + ex_tree_sum(root.left) + ex_tree_sum(root.right)


def ex_contains(root: Node | None, val) -> bool:
    if root is None:
        return False
    return root.val == val or ex_contains(root.left, val) or ex_contains(root.right, val)


def ex_leaves(root: Node | None) -> list:
    if root is None:
        return []
    if root.left is None and root.right is None:
        return [root.val]
    return ex_leaves(root.left) + ex_leaves(root.right)


def ex_root_to_leaf_numbers(root: Node | None) -> list[int]:
    def walk(node, so_far):
        if node is None:
            return []
        number = so_far * 10 + node.val
        if node.left is None and node.right is None:
            return [number]
        return walk(node.left, number) + walk(node.right, number)

    return walk(root, 0)
```
