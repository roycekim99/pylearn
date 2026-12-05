"""
Slicing deep dive: [start:stop:step] and friends

Everything slicing can do: defaults, negatives, out-of-range forgiveness,
reverse steps, the `slice()` object, slice assignment and deletion. You
should know lists, tuples and strings. Slicing is how you parse fixed-
width log lines, chunk data, reverse things, and rotate buffers — all
without a single loop.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The three numbers
# ===========================================================================
section("1. The three numbers")

s = "0123456789"
demo("s[2:5]")                       # start 2 INCLUDED, stop 5 EXCLUDED -> 3 chars
demo("s[:3]")                        # start defaults to 0
demo("s[7:]")                        # stop defaults to len
demo("s[:]")                         # a full copy (for lists: a new list)
demo("s[::3]")                       # step: every third
demo("s[1::2]")                      # odd positions
demo("len(s[2:5]) == 5 - 2")         # handy: stop - start = length
note("Half-open ranges mean s[:k] + s[k:] == s for any k. No off-by-one.")

# ===========================================================================
# 2. Negative indexes and out-of-range forgiveness
# ===========================================================================
section("2. Negative indexes and out-of-range forgiveness")

demo("s[-3:]")                       # last three
demo("s[:-3]")                       # all but the last three
demo("s[-5:-2]")
demo("s[2:100]")                     # stop is clamped, no error
demo("s[100:]")                      # start past the end -> empty, no error
demo("s[5:2]")                       # start after stop -> empty
demo("s[100]")                       # plain INDEXING is NOT forgiving
note("Slices clamp; indexes raise. s[:1] is the safe spelling of s[0].")

# ===========================================================================
# 3. Negative steps
# ===========================================================================
section("3. Negative steps")

demo("s[::-1]")                      # the reverse idiom
demo("s[5:1:-1]")                    # from 5 going DOWN, stopping before 1
demo("s[1:5:-1]")                    # going down from 1 to 5 is impossible -> ''
demo("s[-1:-4:-1]")
demo("s[::-2]")
# With a negative step the defaults flip: start = end, stop = before-start.
demo("s[6::-1]")
demo("s[:6:-1]")

# Palindrome test in one line, and reversing words vs characters:
demo("'racecar' == 'racecar'[::-1]")
demo("' '.join('storage-01 is up'.split()[::-1])")

# ===========================================================================
# 4. slice objects
# ===========================================================================
section("4. slice objects")

# s[a:b:c] is sugar for s[slice(a, b, c)]. A slice is a real object you can
# name, store and reuse — great for fixed-width records.
line = "2026-12-02 10:37 storage-01    OK   "
DATE, TIME, HOST, STATUS = slice(0, 10), slice(11, 16), slice(17, 31), slice(31, 35)
demo("line[DATE]")
demo("line[TIME]")
demo("line[HOST].strip()")
demo("line[STATUS]")
demo("DATE.start, DATE.stop, DATE.step")
demo("slice(None, None, -1)")        # what s[::-1] passes under the hood
demo("slice(-3, None).indices(10)")  # normalise against a length: real (start, stop, step)
demo("slice(2, 100).indices(5)")     # shows the clamping explicitly

# ===========================================================================
# 5. Slice assignment (lists only)
# ===========================================================================
section("5. Slice assignment (lists only)")

nums = list(range(8))
nums[2:4] = ["a", "b"]               # replace a range
demo("nums")
nums[2:4] = ["X"]                    # replacement can be a DIFFERENT length
demo("nums")
nums[1:1] = ["ins1", "ins2"]         # empty slice at an index = insert there
demo("nums")
nums[:2] = []                        # replace with nothing = delete
demo("nums")
nums = list(range(6))
nums[::2] = ["a", "b", "c"]          # extended slices (step != 1) need EXACT length
demo("nums")
demo("nums.__setitem__(slice(None, None, 2), [1])")   # wrong length -> ValueError

# `a[:] = [...]` changes the list IN PLACE (other names see it);
# `a = [...]` rebinds the name (other names don't).
shared = [1, 2, 3]
view = shared
shared[:] = [9]
demo("view")
shared = [7]
demo("view")

# ===========================================================================
# 6. Deleting with slices
# ===========================================================================
section("6. Deleting with slices")

nums = list(range(10))
del nums[::2]                        # drop every even position
demo("nums")
del nums[1:3]
demo("nums")
del nums[:]                          # empty it in place (same as nums.clear())
demo("nums")

# ===========================================================================
# 7. Slices copy (shallowly) and work on any sequence
# ===========================================================================
section("7. Slices copy (shallowly) and work on any sequence")

matrix = [[1, 2], [3, 4]]
top = matrix[:1]                     # new OUTER list ...
top[0].append(99)                    # ... but the inner lists are shared
demo("matrix")
demo("(1, 2, 3, 4)[1:3]")            # tuples slice to tuples
demo("range(10)[2:8:2]")             # ranges slice to ranges (lazily!)
demo("b'bytes'[1:3]")
note("Chapter 09 shows how your own classes accept slices via __getitem__.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_every_other(items: list) -> list:
    """Items at even positions (0, 2, 4, ...). ex_every_other('abcdef')
    -> 'ace' for strings too — slicing keeps the type."""
    todo()


def ex_last_n(items: list, n: int) -> list:
    """
    The last n items. ex_last_n([1, 2, 3, 4], 2) -> [3, 4].
    Edge: n == 0 must return [] (careful: items[-0:] is the WHOLE list).
    n larger than the list returns the whole list.
    """
    todo()


def ex_chunk(items: list, size: int) -> list:
    """Split into consecutive chunks of `size`; the last may be shorter.
    ex_chunk([1, 2, 3, 4, 5], 2) -> [[1, 2], [3, 4], [5]]. [] -> []."""
    todo()


def ex_replace_range(items: list, start: int, stop: int, new: list) -> list:
    """
    Return a NEW list where items[start:stop] is replaced by `new`
    (which may have any length); the input is not modified.
    ex_replace_range([1, 2, 3, 4], 1, 3, ['x']) -> [1, 'x', 4].
    """
    todo()


def ex_parse_fixed(line: str) -> dict:
    """
    Parse a fixed-width record using slice objects:
      columns 0-9 date, 11-15 time, 17-30 host (strip spaces), 31-34 status.
    ex_parse_fixed('2026-12-02 10:37 storage-01    OK  ') ->
    {'date': '2026-12-02', 'time': '10:37', 'host': 'storage-01', 'status': 'OK'}
    (status is stripped too).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("every_other list", ex_every_other, [0, 2, 4], [0, 1, 2, 3, 4])
check("every_other str", ex_every_other, "ace", "abcdef")
check("last_n", ex_last_n, [3, 4], [1, 2, 3, 4], 2)
check("last_n zero", ex_last_n, [], [1, 2, 3], 0)
check("last_n too many", ex_last_n, [1, 2], [1, 2], 9)
check("chunk", ex_chunk, [[1, 2], [3, 4], [5]], [1, 2, 3, 4, 5], 2)
check("chunk empty", ex_chunk, [], [], 3)
check("replace_range", ex_replace_range, [1, "x", 4], [1, 2, 3, 4], 1, 3, ["x"])
_orig = [1, 2, 3]
check("replace_range leaves input alone", lambda: (ex_replace_range(_orig, 0, 1, []), _orig)[1], [1, 2, 3])
check("parse_fixed", ex_parse_fixed,
      {"date": "2026-12-02", "time": "10:37", "host": "storage-01", "status": "OK"},
      "2026-12-02 10:37 storage-01    OK  ")
check("parse_fixed other host", ex_parse_fixed,
      {"date": "2026-01-31", "time": "23:59", "host": "app-01", "status": "WARN"},
      "2026-01-31 23:59 app-01        WARN")

summary()
