"""
Lists: ordered, mutable, everywhere

How to create, index, slice and mutate lists; `sort()` vs `sorted()`;
and the copy/alias pitfalls that bite every beginner once. You should
have read chapter 00 ("names vs objects") and know `for` loops. Lists
are the workhorse container — most data you touch arrives as one.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Creating lists
# ===========================================================================
section("1. Creating lists")

demo("[1, 2, 3]")
demo("[]")
demo("list('storage-01')")                  # any iterable -> list of its items
demo("list(range(4))")
demo("[0] * 4")                      # repetition (careful with nested lists — see 6)
demo("['storage-01', 3.2, True, None]")     # mixed types are allowed, usually unwise

# ===========================================================================
# 2. Indexing and slicing
# ===========================================================================
section("2. Indexing and slicing")

hosts = ["storage-01", "gateway-01", "build-01", "app-01", "kiosk"]
demo("hosts[0]")
demo("hosts[-1]")                    # negative: count from the end
demo("hosts[1:3]")                   # slice: start included, stop EXCLUDED
demo("hosts[:2]")                    # from the beginning
demo("hosts[3:]")                    # to the end
demo("hosts[::2]")                   # every second item (step)
demo("hosts[::-1]")                  # reversed copy
demo("hosts[5]")                     # index out of range -> IndexError
demo("hosts[5:99]")                  # slices never raise; they just shrink
note("Lesson 06 is a whole deep dive on slicing.")

# ===========================================================================
# 3. Mutating
# ===========================================================================
section("3. Mutating")

# Lists are mutable: these methods change the list IN PLACE and return None.
hosts.append("hv-01")
demo("hosts")
hosts.extend(["kvm", "sw1"])         # add each item of an iterable
demo("hosts[-3:]")
hosts.append(["x", "y"])             # append adds ONE item — the whole list
demo("hosts[-1]")
hosts.pop()                          # pop() removes and RETURNS the last item
hosts.insert(1, "storage-backup")        # insert(index, item)
demo("hosts[:3]")
demo("hosts.pop(1)")                 # pop(index)
demo("hosts.remove('build-01')")          # remove(value): first occurrence, returns None
demo("hosts.remove('build-01')")          # gone now -> ValueError
del hosts[0]                         # del by index (or slice)
demo("hosts")
demo("hosts.append('x')")            # the classic: mutators return None!
note("`y = x.append(1)` makes y None. The list changed; nothing was returned.")

# += extends in place; + builds a new list.
a = [1, 2]
alias = a
a += [3]                             # mutates the object `alias` also points to
demo("alias")
a = a + [4]                          # NEW list; alias is left behind
demo("alias, a")

# ===========================================================================
# 4. sort() vs sorted()
# ===========================================================================
section("4. sort() vs sorted()")

loads = [3.2, 0.4, 1.7]
demo("sorted(loads)")                # returns a NEW list
demo("loads")                        # original untouched
demo("loads.sort()")                 # in place, returns None (the trap again)
demo("loads")
names = ["app-01", "STORAGE-01", "build-01", "gateway-01"]
demo("sorted(names)")                # uppercase sorts before lowercase (ASCII)
demo("sorted(names, key=str.lower)") # key= transforms each item for comparison
demo("sorted(names, key=len, reverse=True)")
demo("sorted([3, 'a', 1])")          # mixed types can't be ordered -> TypeError
note("Both sorts are *stable*: equal keys keep their original order.")

# ===========================================================================
# 5. Copies vs aliases
# ===========================================================================
section("5. Copies vs aliases")

original = ["storage-01", "gateway-01"]
alias = original                     # SAME object
copy1 = original.copy()              # new list (also: list(original), original[:])
original.append("build-01")
demo("alias")                        # sees the change
demo("copy1")                        # doesn't

# But .copy() is SHALLOW: the inner objects are shared, not duplicated.
config = [["storage-01", 22], ["gateway-01", 22]]
shallow = config.copy()
shallow[0][1] = 2222                 # mutates the inner list both share
demo("config[0]")
import copy
deep = copy.deepcopy(config)
deep[1][1] = 2222
demo("config[1]")                    # unaffected: deepcopy copied the inner lists too

# ===========================================================================
# 6. The list-of-lists aliasing bug
# ===========================================================================
section("6. The list-of-lists aliasing bug")

# [[0] * 3] * 3 looks like a 3x3 grid, but it's ONE row referenced 3 times.
grid = [[0] * 3] * 3
grid[0][0] = 1
demo("grid")                         # every row changed!
demo("grid[0] is grid[1]")
# Fix: build each row separately with a comprehension (lesson 05).
grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 1
demo("grid")

# ===========================================================================
# 7. Searching and counting
# ===========================================================================
section("7. Searching and counting")

tags = ["lan", "wifi", "lan", "iot"]
demo("'lan' in tags")                # membership test: scans the whole list
demo("tags.count('lan')")
demo("tags.index('iot')")
demo("tags.index('vpn')")            # ValueError if missing — check `in` first
demo("len(tags), min(tags), max(tags)")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_middle(items: list) -> list:
    """
    Return the middle element(s) as a list: one element for odd length,
    the two central ones for even length, [] for an empty list.
    ex_middle([1, 2, 3]) -> [2]; ex_middle([1, 2, 3, 4]) -> [2, 3].
    """
    todo()


def ex_rotate_left(items: list, k: int) -> list:
    """
    Return a NEW list rotated left by k: ex_rotate_left([1, 2, 3, 4], 1)
    -> [2, 3, 4, 1]. k may exceed len(items) (use %); empty list -> [].
    The input list must not be modified.
    """
    todo()


def ex_sort_by_len_then_alpha(words: list) -> list:
    """
    Return a new list sorted by length, and alphabetically among words of
    the same length. ex_sort_by_len_then_alpha(['bb', 'a', 'ab', 'c'])
    -> ['a', 'c', 'ab', 'bb']. Hint: a key that returns a tuple.
    """
    todo()


def ex_make_grid(rows: int, cols: int) -> list:
    """
    Return a rows x cols grid of zeros where every row is an INDEPENDENT
    list (so changing one cell changes only that cell).
    ex_make_grid(2, 3) -> [[0, 0, 0], [0, 0, 0]].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _rows_independent(g):
    if not g:
        return False
    g[0][0] = 9
    return g[1][0] == 0


check("middle odd", ex_middle, [2], [1, 2, 3])
check("middle even", ex_middle, [2, 3], [1, 2, 3, 4])
check("middle empty", ex_middle, [], [])
check("rotate_left 1", ex_rotate_left, [2, 3, 4, 1], [1, 2, 3, 4], 1)
check("rotate_left 6 == 2", ex_rotate_left, [3, 4, 1, 2], [1, 2, 3, 4], 6)
check("rotate_left empty", ex_rotate_left, [], [], 3)
_src = [1, 2, 3]
check("rotate_left leaves input alone", lambda: (ex_rotate_left(_src, 1), _src)[1], [1, 2, 3])
check("sort_by_len_then_alpha", ex_sort_by_len_then_alpha,
      ["a", "c", "ab", "bb"], ["bb", "a", "ab", "c"])
check("make_grid shape", ex_make_grid, [[0, 0, 0], [0, 0, 0]], 2, 3)
check("make_grid rows independent", lambda: _rows_independent(ex_make_grid(2, 2)), True)

summary()
