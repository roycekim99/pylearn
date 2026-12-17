"""
Stacks: last in, first out

You will use a plain list as a stack and see which jobs it fits. You should
know lists, loops and string methods.

It matters because undo buttons, browser history and Python's own function
calls all work this way: the newest thing is handled first.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A list is already a stack
# ===========================================================================
section("1. A list is already a stack")

# A stack only works at one end of the list: the end. `append` pushes an item
# there, `pop` takes the newest item back, and `[-1]` looks at it without taking.
plates = []
plates.append("blue")
plates.append("red")
plates.append("green")
demo("plates[-1]")
demo("plates.pop()")
demo("plates")

# Pushing and popping at the end are both O(1). `pop(0)` and `insert(0, x)` are
# O(n), because every other item has to move. Use collections.deque for a queue.

# ===========================================================================
# 2. Empty stacks
# ===========================================================================
section("2. Empty stacks")

# Popping an empty list raises, and so does looking at its top.
empty = []
demo("empty.pop()")
demo("empty[-1]")

# An empty list is falsy, so guard with `if stack:` or `while stack:`.
demo("empty[-1] if empty else None")

# ===========================================================================
# 3. Undo
# ===========================================================================
section("3. Undo")

# Each change pushes what you need to reverse it. Undo pops the newest one.
volume = 5
history = []
for change in [+2, +1, -4]:
    history.append(volume)           # save the old value first
    volume += change
demo("volume, history")
volume = history.pop()
demo("volume")
volume = history.pop()
demo("volume, history")

# ===========================================================================
# 4. The call stack
# ===========================================================================
section("4. The call stack")

# When a function calls another, Python remembers where to return to. The
# last function called is the first to finish.
def boil():
    print("  boil: start")
    print("  boil: done")

def make_tea():
    print("make_tea: start")
    boil()
    print("make_tea: done")

make_tea()

# You can do the same by hand. A stack of "things still to do" replaces
# recursion, here to flatten folders nested to any depth.
todo_items = [["a.txt", ["b.txt", ["c.txt"]], "d.txt"]]
files = []
while todo_items:
    item = todo_items.pop()
    if isinstance(item, list):
        todo_items.extend(reversed(item))   # reversed, so the first pops first
    else:
        files.append(item)
demo("files")
note("A stack you manage yourself has no recursion limit.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_backspace(keys: str) -> str:
    """
    Each "<" deletes the character typed before it. With nothing to delete it
    does nothing. Return the final text. ex_backspace("cax<t") -> "cat"
    """
    todo()


def ex_browser(actions: list[str]) -> str:
    """
    Start on "home". Any action other than "back" visits that page. "back"
    returns to the previous page and does nothing on "home".
    ex_browser(["news", "mail", "back"]) -> "news"
    """
    todo()


def ex_simplify_path(path: str) -> str:
    """
    Clean up an absolute path: "." means here, ".." means one folder up, and
    repeated or trailing "/" are dropped. ".." at the root stays at the root.
    ex_simplify_path("/home//admin/../pi/./") -> "/home/pi"
    Hint: look up str.split.
    """
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

check("backspace", ex_backspace, "cat", "cax<t")
check("backspace on empty", ex_backspace, "b", "<<a<<b")
check("browser", ex_browser, "news", ["news", "mail", "back"])
check("browser back at home", ex_browser, "home", ["back", "back"])
check("simplify_path", ex_simplify_path, "/home/pi", "/home//admin/../pi/./")
check("simplify_path above root", ex_simplify_path, "/", "/../..")
summary()
