"""
Strings: building, slicing, and f-strings

Text is the most common data type you will touch. This lesson covers how to
write string literals, index and slice them, the methods you'll use daily,
and f-strings — the modern way to format. Chapter 05 goes much deeper.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Writing string literals
# ===========================================================================
section("1. Writing string literals")

demo("'single quotes'")
demo('"double quotes"')               # identical; pick one and be consistent
demo("\"it's\"")                      # use the other quote to avoid escaping
demo("'it\\'s'")                      # or escape with backslash
demo("'line1\\nline2'")               # \n newline, \t tab, \\ backslash
print('line1\nline2')                 # print() renders the escape
demo("r'C:\\new\\table'")             # r'' raw string: backslashes are literal
note("Raw strings matter for regex and Windows paths.")
multi = """Line one
Line two
Line three"""
demo("multi.count('\\n')")            # triple quotes allow real newlines
demo("'abc' 'def'")                   # adjacent literals concatenate at compile time
demo("len('lab')")

# ===========================================================================
# 2. Indexing and slicing
# ===========================================================================
section("2. Indexing and slicing")

s = "app-01-prod"
demo("s[0]")                          # first character (index 0!)
demo("s[-1]")                         # last
demo("s[0:6]")                        # slice: start inclusive, stop EXCLUSIVE
demo("s[:6]")                         # omitted start = 0
demo("s[7:]")                         # omitted stop = end
demo("s[::2]")                        # step: every second char
demo("s[::-1]")                       # negative step: reversed. Classic trick.
demo("s[100:200]")                    # slices never raise; indexes do:
demo("s[100]")
note("Slice = [start:stop:step]. stop is exclusive so s[:n] + s[n:] == s.")

# ===========================================================================
# 3. Strings are immutable
# ===========================================================================
section("3. Strings are immutable")

demo("s.upper()")                     # every method returns a NEW string
demo("s")                             # s unchanged
s2 = s.replace("prod", "test")        # to 'change' a string, rebind the name
demo("s2")

# ===========================================================================
# 4. Everyday methods
# ===========================================================================
section("4. Everyday methods")

line = "  storage-01, gateway-01 ,app-01  "
demo("line.strip()")                  # remove surrounding whitespace
demo("line.split(',')")               # -> list of pieces (chapter 03: lists)
demo("[p.strip() for p in line.split(',')]")
demo("', '.join(['a', 'b', 'c'])")   # join is a STRING method taking a list
demo("'Hello'.lower(), 'hello'.capitalize(), 'hello world'.title()")
demo("'app-01'.startswith('app'), 'app-01'.endswith('x')")
demo("'app-01'.find('p'), 'app-01'.find('z')")   # -1 when not found
demo("'app-01'.index('z')")                      # index raises instead
demo("'prod' in s")                   # membership test: the pythonic 'contains'
demo("'7'.isdigit(), 'ab'.isalpha(), ''.isdigit()")
demo("'42'.zfill(5), 'hi'.center(8, '*')")

# ===========================================================================
# 5. f-strings
# ===========================================================================
section("5. f-strings")

name, cores, load = "app-01", 6, 0.73456
# Prefix f, put expressions in {braces}. Any expression works.
demo("f'{name} has {cores} cores'")
demo("f'{cores * 2} threads'")
demo("f'{load:.2f}'")                 # format spec after a colon: 2 decimals
demo("f'{load:.1%}'")                 # as percent
demo("f'{cores:>5}|'")                # right-align in width 5
demo("f'{name:<10}|'")                # left-align
demo("f'{name:^10}|'")                # centre
demo("f'{1234567:,}'")                # thousands separator
demo("f'{255:08b} {255:x} {255:#x}'") # binary padded to 8, hex, hex with prefix
demo("f'{name=}'")                    # 3.8+: debug form prints name=value
demo("f'{name!r}'")                   # !r uses repr(): shows the quotes
demo("f'{{literal braces}}'")
note("Before f-strings: 'Hello %s' % name  and  'Hello {}'.format(name).",
     "You'll see them in old code; write f-strings yourself.")

# ===========================================================================
# 6. Converting other things to strings
# ===========================================================================
section("6. Converting other things to strings")

demo("str(42), str(3.0), str(None), str([1, 2])")
demo("repr('hi'), str('hi')")          # repr is for developers, str for users
demo("'cores: ' + str(cores)")        # or just use an f-string

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_initials(full_name: str) -> str:
    """'Grace Hopper' -> 'G.H.'   'ada lovelace' -> 'A.L.'  (uppercase, dots after each)"""
    todo()


def ex_is_palindrome(word: str) -> bool:
    """True if word reads the same backwards, ignoring case. 'Level' -> True."""
    todo()


def ex_mask_secret(secret: str) -> str:
    """
    Show only the last 4 characters, mask the rest with '*':
    'hunter2-token' -> '*********oken'. For 4 or fewer chars return it unchanged.
    """
    todo()


def ex_table_row(host: str, ip: str, up: bool) -> str:
    """
    Return one fixed-width row: host left-aligned in 12, ip left-aligned in 15,
    then 'UP' or 'DOWN'. ex_table_row('storage-01', '10.0.0.5', True)
    -> 'storage-01  10.0.0.5       UP'   (exactly: 12 + 15 chars then status)
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("initials", ex_initials, "G.H.", "Grace Hopper")
check("initials lowercase", ex_initials, "A.L.", "ada lovelace")
check("palindrome", ex_is_palindrome, True, "Level")
check("not palindrome", ex_is_palindrome, False, "app-01")
check("mask_secret", ex_mask_secret, "*********oken", "hunter2-token")
check("mask_secret short", ex_mask_secret, "abc", "abc")
check("table_row up", ex_table_row, "storage-01  10.0.0.5       UP", "storage-01", "10.0.0.5", True)
check("table_row down", ex_table_row, "gateway-01  10.0.0.3       DOWN", "gateway-01", "10.0.0.3", False)

summary()
