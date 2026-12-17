"""
Tries: a tree of nested dicts

Covers building a tree from dicts, end markers and collecting what sits below a
node. You should already know dicts, loops and recursion. This is how a shell
or editor can suggest completions as you type.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why a tree of letters
# ===========================================================================
section("1. Why a tree of letters")

# Say you have hostnames and you type "gat". Checking every name works, but the
# time grows with the number of names. In a tree you follow three letters and
# you are already where all the matches are.
hosts = ["gallery", "gateway-01", "router"]
demo("[h for h in hosts if h.startswith('gat')]")

# ===========================================================================
# 2. setdefault builds the path
# ===========================================================================
section("2. setdefault builds the path")

# d.setdefault(key, value) returns d[key], and creates it first if missing.
# That lets you step down a tree while building it.
tree: dict = {}
node = tree
for letter in "ab":
    node = node.setdefault(letter, {})
demo("tree")

node = tree
for letter in "ac":                   # reuses "a", adds "c" beside "b"
    node = node.setdefault(letter, {})
demo("tree")

# ===========================================================================
# 3. Following a path that may not exist
# ===========================================================================
section("3. Following a path that may not exist")

# Folders work the same way: each level is a dict inside a dict. Reading must
# not create anything, so use get() and give up when it returns None.
disk = {"etc": {"nginx": {}, "ssh": {}}, "home": {"admin": {}}}


def folder(path: list[str]) -> dict | None:
    here = disk
    for part in path:
        here = here.get(part)
        if here is None:
            return None
    return here


demo("folder(['etc'])")
demo("folder(['var', 'log'])")
demo("folder(['home', 'admin'])")     # an empty dict: it exists
note("{} is falsy, so test with `is None`, not with `if not here`.")

# ===========================================================================
# 4. Visiting everything below a node
# ===========================================================================
section("4. Visiting everything below a node")


# A function that calls itself for each child reaches the whole subtree.
def paths(here: dict, prefix: str = "") -> list[str]:
    out: list[str] = []
    for name, below in sorted(here.items()):
        out.append(prefix + "/" + name)
        out.extend(paths(below, prefix + "/" + name))
    return out


for line in paths(disk):
    print(line)

# In a word tree you also need to know where a word stops, because "car" ends
# in the middle of "cart". Store a key that no letter can be, such as "$".
car: dict = {"c": {"a": {"r": {"$": True, "t": {"$": True}}}}}
demo("'$' in car['c']['a']['r']")
demo("'$' in car['c']['a']")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_nest(paths_in: list[str]) -> dict:
    """Turn paths into nested dicts. ["a/b", "a/c"] -> {"a": {"b": {}, "c": {}}}."""
    todo()


def ex_prefix_counts(words: list[str], prefix: str) -> int:
    """How many words start with prefix? Build a tree where every node keeps a
    count of the words that pass through it, then walk the prefix.
    (["tea", "ten", "to"], "te") -> 2."""
    todo()


def ex_suggest(words: list[str], typed: str) -> list[str]:
    """All words that start with `typed`, alphabetical, each once. Use a tree
    with "$" marks. (["cart", "car", "dog"], "ca") -> ["car", "cart"]."""
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("nest", ex_nest, {"a": {"b": {}, "c": {}}}, ["a/b", "a/c"])
check("nest shares deeper paths", ex_nest, {"x": {"y": {"z": {}}}}, ["x/y", "x/y/z"])
check("prefix_counts", ex_prefix_counts, 2, ["tea", "ten", "to"], "te")
check("prefix_counts missing", ex_prefix_counts, 0, ["tea"], "x")
check("suggest", ex_suggest, ["car", "cart"], ["cart", "car", "dog"], "ca")
check("suggest nothing", ex_suggest, [], ["dog"], "cat")
check("suggest everything", ex_suggest, ["a", "b"], ["b", "a", "b"], "")
summary()
