"""
Serialize and Deserialize Binary Tree (LeetCode 297)
Pattern: Trees

Write a class `Codec` with two methods:

    serialize(root)     turn a binary tree into one string
    deserialize(data)   turn that string back into an equal tree

The format of the string is up to you. `deserialize` must work from the string
alone: the tests call it on a new `Codec` object.

A tree is written as a list in level order, with None for a missing child.

Examples:
    [1, 2, 3, None, None, 4, 5]  ->  some string  ->  [1, 2, 3, None, None, 4, 5]
    []                           ->  some string  ->  []

Constraints:
    0 <= number of nodes <= 10_000
    -1_000 <= node.val <= 1_000
"""
from toolkit import TreeNode, build_tree, check, run_problem, todo, tree_to_list


# --- YOUR CODE -------------------------------------------------------------

class Codec:
    def __init__(self) -> None:
        todo()

    def serialize(self, root: TreeNode | None) -> str:
        todo()

    def deserialize(self, data: str) -> TreeNode | None:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def roundtrip(values):
        data = solve().serialize(build_tree(values))
        if not isinstance(data, str):
            return "serialize must return a str"
        return tree_to_list(solve().deserialize(data))

    def case(name, values):
        check(name, roundtrip, values, values)

    case("example: two levels below the root", [1, 2, 3, None, None, 4, 5])
    case("empty tree", [])
    case("one node with value 0", [0])
    case("child on the left only", [1, 2])
    case("child on the right only", [1, None, 2])
    case("negative and many-digit values", [-1, -1000, 1000, 10, None, -10])
    case("the same value everywhere", [1, 1, 1, 1, None, None, 1])
    case("a gap in the middle of a level", [1, 2, 3, None, 4, None, 5, 6])
    case("a chain of 500 nodes", [7] + [v for _ in range(499) for v in (None, 7)])


run_problem(tests, Codec)
