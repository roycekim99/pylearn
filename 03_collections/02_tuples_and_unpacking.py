"""
Tuples and unpacking

Tuples are immutable sequences: fixed records like (host, port). The real
power is *unpacking* — pulling a tuple apart into names in one line,
including `*rest`, swaps and nested shapes. You should know lists.
Unpacking shows up in every `for k, v in d.items()`, every function
returning two values, and every `a, b = b, a` you'll ever write.
"""

from collections import namedtuple

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Tuples are immutable sequences
# ===========================================================================
section("1. Tuples are immutable sequences")

endpoint = ("storage-01", 22)
demo("endpoint[0]")
demo("endpoint[-1]")
demo("len(endpoint)")

def change_port(ep):
    ep[1] = 2222                     # item assignment on a tuple ...

demo("change_port(endpoint)")        # ... -> TypeError: immutable
demo("endpoint + ('tcp',)")          # you can build NEW tuples from old ones
demo("endpoint * 2")

# Immutable means the tuple's SLOTS can't be rebound. An object INSIDE
# can still be mutated if it is itself mutable:
record = ("storage-01", [22, 443])
record[1].append(8080)
demo("record")
note("A tuple is a fixed-length record; a list is a growable collection.",
     "Use tuples for 'these N things belong together', lists for 'many of the same'.")

# ===========================================================================
# 2. The single-element tuple comma
# ===========================================================================
section("2. The single-element tuple comma")

# Parentheses don't make a tuple — the COMMA does.
demo("(1)")
demo("type((1))")
demo("(1,)")
demo("type((1,))")
demo("1,")                           # also a tuple; parens are just for grouping
demo("()")                           # the empty tuple is the exception
demo("tuple('ab')")                  # tuple() converts any iterable

# ===========================================================================
# 3. Packing and unpacking
# ===========================================================================
section("3. Packing and unpacking")

pair = "app-01", "10.20.1.31"        # packing: commas build a tuple
host, ip = pair                      # unpacking: one name per item
demo("host")
demo("ip")

# Count must match exactly, or you get a ValueError:
def too_few():
    a, b = (1, 2, 3)
demo("too_few()")

# Swap without a temp variable: the right side is packed FIRST, then unpacked.
lo, hi = 10, 3
lo, hi = hi, lo
demo("(lo, hi)")

# Any iterable unpacks, not just tuples:
first, second, third = "web"
demo("(first, second, third)")
k, v = {"cpu": 0.4}.popitem()
demo("(k, v)")

# ===========================================================================
# 4. Star unpacking
# ===========================================================================
section("4. Star unpacking")

readings = [0.4, 1.7, 0.9, 3.2, 2.1]
first, *rest = readings
demo("(first, rest)")                # *rest is always a LIST
*init, last = readings
demo("(init, last)")
head, *middle, tail = readings
demo("(head, middle, tail)")
a, *b = [1]                          # the star can soak up zero items
demo("(a, b)")
demo("[*readings, 9.9]")             # star also SPLATS inside a new list/tuple
demo("(*'ab', *'cd')")
note("Only ONE starred name per assignment target.")

# ===========================================================================
# 5. Nested unpacking
# ===========================================================================
section("5. Nested unpacking")

sensors = [("storage-01", ("10.20.1.5", 22)), ("gateway-01", ("10.20.1.3", 22))]
for name, (addr, port) in sensors:       # the shape mirrors the data
    print(f"  {name:<10} {addr}:{port}")

for i, (name, _) in enumerate(sensors, start=1):   # `_` = "I don't need this"
    print(f"  #{i} {name}")

# ===========================================================================
# 6. Tuples as dict keys, and namedtuple
# ===========================================================================
section("6. Tuples as dict keys, and namedtuple")

# Tuples are hashable (if their contents are), so they can be dict keys
# and set members. Lists can't.
temps = {(0, 0): 21.5, (0, 1): 22.0}
demo("temps[(0, 1)]")
demo("temps[0, 1]")                  # the parens are optional in a subscript
demo("{[0, 0]: 21.5}")               # list key -> TypeError: unhashable
demo("hash(('storage-01', [22]))")          # a tuple holding a list isn't hashable either

# namedtuple: a tuple whose fields also have names. Full treatment ch 09/14.
Endpoint = namedtuple("Endpoint", ["host", "port"])
ep = Endpoint("storage-01", 22)
demo("ep.host")
demo("ep[1]")                        # still a tuple
demo("ep")
h, p = ep                            # still unpacks

# ===========================================================================
# 7. Tuple methods and comparison
# ===========================================================================
section("7. Tuple methods and comparison")

t = (3, 1, 3, 2)
demo("t.count(3)")
demo("t.index(2)")
demo("(1, 2, 3) < (1, 2, 4)")        # lexicographic: compare item by item
demo("('b', 0) < ('a', 99)")
demo("sorted([('storage-01', 3), ('build-01', 3), ('build-01', 1)])")
note("Lexicographic comparison is why `key=lambda h: (h.priority, h.name)` works.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_min_max(nums: list) -> tuple:
    """Return (smallest, largest) of a non-empty list. ex_min_max([4, 1, 9])
    -> (1, 9). A single-element list -> (x, x)."""
    todo()


def ex_first_and_rest(items: list) -> tuple:
    """
    Return (first_item, list_of_the_rest) using star unpacking.
    ex_first_and_rest(['storage-01', 'build-01', 'hv-01']) -> ('storage-01', ['build-01', 'hv-01']).
    Single item -> (item, []).
    """
    todo()


def ex_swap_pairs(pairs: list) -> list:
    """Given a list of 2-tuples, return a new list with each pair swapped.
    ex_swap_pairs([('a', 1), ('b', 2)]) -> [(1, 'a'), (2, 'b')]."""
    todo()


def ex_index_by_coord(cells: list) -> dict:
    """
    cells is a list of (x, y, label) tuples. Return a dict mapping the
    (x, y) tuple to its label. Later duplicates overwrite earlier ones.
    ex_index_by_coord([(0, 0, 'storage-01'), (1, 0, 'build-01')])
    -> {(0, 0): 'storage-01', (1, 0): 'build-01'}.
    """
    todo()


def ex_column_sums(rows: list) -> tuple:
    """
    rows is a list of equal-length tuples. Return a tuple of column totals.
    ex_column_sums([(1, 2, 3), (10, 20, 30)]) -> (11, 22, 33).
    Hint: look up what zip(*rows) does — the star unpacks rows into args.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("min_max", ex_min_max, (1, 9), [4, 1, 9])
check("min_max single", ex_min_max, (7, 7), [7])
check("first_and_rest", ex_first_and_rest, ("storage-01", ["build-01", "hv-01"]), ["storage-01", "build-01", "hv-01"])
check("first_and_rest single", ex_first_and_rest, ("storage-01", []), ["storage-01"])
check("swap_pairs", ex_swap_pairs, [(1, "a"), (2, "b")], [("a", 1), ("b", 2)])
check("swap_pairs empty", ex_swap_pairs, [], [])
check("index_by_coord", ex_index_by_coord, {(0, 0): "storage-01", (1, 0): "build-01"},
      [(0, 0, "storage-01"), (1, 0, "build-01")])
check("index_by_coord overwrite", ex_index_by_coord, {(0, 0): "b"}, [(0, 0, "a"), (0, 0, "b")])
check("column_sums", ex_column_sums, (11, 22, 33), [(1, 2, 3), (10, 20, 30)])
check("column_sums one row", ex_column_sums, (5, 6), [(5, 6)])

summary()
