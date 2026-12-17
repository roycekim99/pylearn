"""
Trees: recursion and ways to walk

A tree is a node whose children are trees too. You should know classes and
functions, and chapter 25 helps. It is worth learning because folders, JSON
and web pages have this shape, and one small recursive function can handle
any depth of them.
"""

from collections import deque

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A node with two children
# ===========================================================================
section("1. A node with two children")


# toolkit.py has this class as TreeNode, and the problems use that one.
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


#            router
#           /      \
#       app-01    storage-01
#       /    \
#    camera  speaker
#
# The top node is the root. A node with no children is a leaf.
root = Node("router",
            Node("app-01", Node("camera"), Node("speaker")),
            Node("storage-01"))

demo("root.val")
demo("root.left.right.val")
demo("root.right.left")              # no child there

# ===========================================================================
# 2. Recursion: the empty case and one step
# ===========================================================================
section("2. Recursion: the empty case and one step")


# To count the nodes, say what an empty tree gives, then assume the function
# already works for both children and combine the two answers.
def count(node):
    if node is None:
        return 0
    return 1 + count(node.left) + count(node.right)


demo("count(root)")
demo("count(root.left)")             # any node is the root of a smaller tree
demo("count(None)")

# ===========================================================================
# 3. Three orders
# ===========================================================================
section("3. Three orders")


# The only difference is when you take the node's own value.
def preorder(node):                  # node, left, right
    return [node.val, *preorder(node.left), *preorder(node.right)] if node else []


def inorder(node):                   # left, node, right
    return [*inorder(node.left), node.val, *inorder(node.right)] if node else []


def postorder(node):                 # left, right, node
    return [*postorder(node.left), *postorder(node.right), node.val] if node else []


demo("preorder(root)")
demo("inorder(root)")
demo("postorder(root)")
note("Postorder is what you need when the children must be done first,",
     "such as adding up folder sizes.")

# ===========================================================================
# 4. Walking with a queue
# ===========================================================================
section("4. Walking with a queue")


# A queue visits the nodes closest to the root first. This is called
# breadth-first search. deque.popleft() takes from the front.
def nearest_first(root):
    seen = []
    queue = deque([root] if root else [])
    while queue:
        node = queue.popleft()
        seen.append(node.val)
        queue.extend(child for child in (node.left, node.right) if child)
    return seen


demo("nearest_first(root)")
note("Swap popleft() for pop() and the queue becomes a stack, which goes",
     "deep first. Neither one uses recursion.")

# ===========================================================================
# 5. Passing information down
# ===========================================================================
section("5. Passing information down")


# A child cannot see its parent. If it needs to know something about the way
# there, pass it as an argument.
def labels(node, prefix=""):
    if node is None:
        return []
    here = f"{prefix}/{node.val}"
    return [here, *labels(node.left, here), *labels(node.right, here)]


for path in labels(root):
    print(path)


# Python stops after about 1000 nested calls. A very tall, thin tree needs the
# queue or stack version.
def make_chain(n):
    top = None
    for i in range(n):
        top = Node(i, top)
    return top


tall = make_chain(5000)
demo("count(tall)")                  # raises RecursionError
demo("len(nearest_first(tall))")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.


def ex_tree_sum(root: Node | None) -> int:
    """Return the sum of every value in the tree. An empty tree gives 0."""
    todo()


def ex_contains(root: Node | None, val) -> bool:
    """Return True if any node in the tree holds val, otherwise False."""
    todo()


def ex_leaves(root: Node | None) -> list:
    """
    Return the values of the leaves (nodes with no children), left to right.
    For the router tree above: ['camera', 'speaker', 'storage-01'].
    """
    todo()


def ex_root_to_leaf_numbers(root: Node | None) -> list[int]:
    """
    Every node holds one digit. Return the number spelled along each path from
    the root to a leaf, left to right. Root 1 with children 2 and 3 -> [12, 13].
    An empty tree gives [].
    """
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

_nums = Node(4, Node(9, Node(5), Node(1)), Node(0))

check("tree_sum", ex_tree_sum, 19, _nums)
check("tree_sum empty", ex_tree_sum, 0, None)
check("contains deep value", ex_contains, True, _nums, 1)
check("contains missing value", ex_contains, False, _nums, 7)
check("leaves", ex_leaves, ["camera", "speaker", "storage-01"], root)
check("leaves of one node", ex_leaves, [2], Node(2))
check("root_to_leaf_numbers", ex_root_to_leaf_numbers, [495, 491, 40], _nums)
check("root_to_leaf_numbers empty", ex_root_to_leaf_numbers, [], None)

summary()
