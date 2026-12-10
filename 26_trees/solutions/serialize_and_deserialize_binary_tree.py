"""
Serialize and Deserialize Binary Tree: worked solution

Idea: write the tree level by level and put a marker for every missing child.
Reading it back, take the parents in the same order and give each one the next
two entries as its children.

Time: O(n) both ways. Space: O(n).

Usual mistake: leaving out the markers for missing children, so different trees
give the same string. Joining digits without a separator has the same problem.
A recursive version works too, but a tree 10,000 levels tall is too deep for
Python's default limit.
"""
from toolkit import TreeNode


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        nodes = [root]
        for node in nodes:
            if node:
                nodes += (node.left, node.right)
        return ",".join(str(node.val) if node else "#" for node in nodes)

    def deserialize(self, data: str) -> TreeNode | None:
        nodes = [None if t == "#" else TreeNode(int(t)) for t in data.split(",")]
        children = iter(nodes[1:])
        for node in nodes:
            if node:
                node.left, node.right = next(children), next(children)
        return nodes[0]
