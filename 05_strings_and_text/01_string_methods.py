"""
String methods: the fifteen you use every day

str has about 45 methods; you will use fifteen of them constantly. This
lesson covers cleaning (strip), cutting and gluing (split/join/partition),
searching (find/index/count), testing (startswith/endswith/is*), case work
(casefold/title) and padding (zfill/center), plus how to chain them.
You should already know indexing, slicing and that str is immutable.

Why it matters: half the bugs in log parsers and config loaders are string
handling. These methods, used idiomatically, are what prevents them.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Cleaning: strip, lstrip, rstrip, removeprefix/removesuffix
# ===========================================================================
section("1. Cleaning: strip, lstrip, rstrip, removeprefix/removesuffix")

raw = "   storage-01.local  \n"
demo("raw.strip()")                 # both ends, whitespace by default
demo("raw.lstrip()")                # left only
demo("raw.rstrip()")                # right only — the usual choice for lines

# strip() with an argument takes a SET OF CHARACTERS, not a substring.
# This surprises everyone once:
demo("'www.example.com'.strip('w.')")      # strips any of w and . -> fine here
demo("'wow.example.wow'.strip('wow')")     # eats the dots' neighbours too
# For a literal prefix/suffix use removeprefix / removesuffix (3.9+):
demo("'www.example.com'.removeprefix('www.')")
demo("'backup.tar.gz'.removesuffix('.gz')")

# ===========================================================================
# 2. Cutting and gluing: split, join, splitlines
# ===========================================================================
section("2. Cutting and gluing: split, join, splitlines")

line = "app-01  10.20.1.31   online"
demo("line.split()")                # no argument: any run of whitespace, no empties
demo("line.split(' ')")             # explicit separator: EVERY space counts -> empties
demo("'a,b,,c'.split(',')")         # empty fields are preserved with a separator
demo("'k=v=w'.split('=', 1)")       # maxsplit: stop after one cut
demo("'k=v=w'.rsplit('=', 1)")      # same, from the right

# join is a method of the SEPARATOR, and every element must be a str.
hosts = ["storage-01", "gateway-01", "app-01"]
demo("', '.join(hosts)")
demo("'-'.join('abc')")             # any iterable of strings works
demo("', '.join([1, 2, 3])")        # TypeError: ints are not strings
demo("', '.join(str(n) for n in [1, 2, 3])")

text = "line one\nline two\r\nline three"
demo("text.splitlines()")           # knows about \n, \r\n and more
demo("text.split('\\n')")           # naive split leaves a stray \r behind

# ===========================================================================
# 3. Searching: in, find, index, count, replace
# ===========================================================================
section("3. Searching: in, find, index, count, replace")

msg = "disk /dev/sda1 at 91% — disk /dev/sdb1 at 40%"
demo("'sda1' in msg")               # the usual question: is it there at all?
demo("msg.find('disk')")            # index of first hit
demo("msg.find('disk', 5)")         # search from position 5
demo("msg.rfind('disk')")           # last hit
demo("msg.find('nvme')")            # -1 when absent (easy to misuse as 'truthy')
demo("msg.index('nvme')")           # same search, but raises ValueError
note("find() returns -1 on miss; -1 is a VALID index (last char), so never",
     "write `if msg.find(x):` — write `if x in msg:` or compare with -1.")
demo("msg.count('disk')")
demo("msg.replace('disk', 'volume')")
demo("msg.replace('disk', 'volume', 1)")   # count argument: only the first

# ===========================================================================
# 4. Testing: startswith, endswith, is* methods
# ===========================================================================
section("4. Testing: startswith, endswith, is* methods")

name = "backup_2026-12-02.tar.gz"
demo("name.startswith('backup')")
demo("name.endswith(('.gz', '.zst', '.xz'))")   # a TUPLE of options is allowed
demo("'42'.isdigit()")
demo("'-42'.isdigit()")             # the sign is not a digit -> False
demo("'²'.isdigit(), '²'.isdecimal()")   # superscript 2 is a digit but not decimal
demo("'storage01'.isalnum(), 'storage-01'.isalnum()")
demo("'   '.isspace(), ''.isspace()")    # empty string -> False for every is*()

# ===========================================================================
# 5. partition: split exactly once, keep the separator
# ===========================================================================
section("5. partition: split exactly once, keep the separator")

# partition returns a 3-tuple (before, sep, after). It never fails: if the
# separator is missing you get (whole, '', ''). This beats split('=', 1)
# because unpacking always works.
demo("'port=8080'.partition('=')")
demo("'no_equals_here'.partition('=')")
demo("'no_equals_here'.split('=', 1)")      # one element -> unpacking would crash
demo("'archive.tar.gz'.rpartition('.')")    # from the right: last suffix

# ===========================================================================
# 6. Case: upper, lower, casefold, title, capitalize
# ===========================================================================
section("6. Case: upper, lower, casefold, title, capitalize")

demo("'STORAGE-01'.lower() == 'storage-01'")
demo("'straße'.lower() == 'STRASSE'.lower()")      # False: ß stays ß
demo("'straße'.casefold() == 'STRASSE'.casefold()")  # True: casefold is for comparing
note("Use casefold() for case-insensitive comparison, lower() for display.")
demo("'disk usage report'.title()")
demo("\"o'neil's disk\".title()")   # title() capitalises after EVERY non-letter
demo("'disk usage'.capitalize()")   # only the first character of the string
demo("'MiXeD'.swapcase()")

# ===========================================================================
# 7. Padding: zfill, center, ljust, rjust
# ===========================================================================
section("7. Padding: zfill, center, ljust, rjust")

demo("'7'.zfill(3)")
demo("'-7'.zfill(4)")               # zfill is sign-aware
demo("'storage-01'.ljust(14) + '|'")
demo("'storage-01'.rjust(14, '.') + '|'")
demo("' cpu '.center(20, '=')")
note("Chapter 05/02 shows f-string alignment, which usually reads better.")

# ===========================================================================
# 8. Chaining, and the immutability reminder
# ===========================================================================
section("8. Chaining, and the immutability reminder")

# Every method returns a NEW string, so you can chain them left to right.
ugly = "  App-01.LOCAL. "
demo("ugly.strip().rstrip('.').casefold().replace('-', '_')")

s = "storage-01"
s.upper()                           # result thrown away — s is unchanged!
demo("s")
s = s.upper()                       # rebind the name to the new string
demo("s")

# A str is not a list of characters. Convert when you need to mutate.
chars = list("app-01")
chars[0] = "A"
demo("chars")
demo("''.join(chars)")
demo("'app-01'[::-1]")              # slicing reverses without a list detour
note("Building a long string with += in a loop is O(n^2)-ish in spirit;",
     "collect pieces in a list and ''.join(pieces) once at the end.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_clean_hostname(raw: str) -> str:
    """
    Normalise a hostname: strip surrounding whitespace, drop ONE trailing
    dot if present, and lowercase it (casefold).
    ex_clean_hostname(' STORAGE-01.Local. ') -> 'storage-01.local'
    """
    todo()


def ex_split_kv(line: str) -> tuple:
    """
    Split 'key = value' into ('key', 'value') with both sides stripped.
    The value may itself contain '=' and must be kept whole.
    If there is no '=' at all return (line.strip(), None).
    ex_split_kv('url = http://x/?a=b') -> ('url', 'http://x/?a=b')
    Hint: str.partition.
    """
    todo()


def ex_snake_to_title(name: str) -> str:
    """
    Turn a snake_case identifier into Title Case words.
    ex_snake_to_title('disk_usage_pct') -> 'Disk Usage Pct'
    Single words work too: 'cpu' -> 'Cpu'.
    """
    todo()


def ex_pad_ids(ids: list, width: int) -> list:
    """
    Return the ids as zero-padded strings of the given width.
    ex_pad_ids([1, 42, 7], 3) -> ['001', '042', '007']
    Numbers already wider than `width` are left as they are: [1234] -> ['1234'].
    """
    todo()


def ex_split_suffix(filename: str) -> tuple:
    """
    Split a filename into (base, extension) at the LAST dot.
    ex_split_suffix('backup.tar.gz') -> ('backup.tar', 'gz')
    No dot -> (filename, ''). Hint: look up str.rpartition and think about
    what it returns when the separator is missing.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("clean_hostname", ex_clean_hostname, "storage-01.local", " STORAGE-01.Local. ")
check("clean_hostname: already clean", ex_clean_hostname, "gateway-01", "gateway-01")

check("split_kv", ex_split_kv, ("url", "http://x/?a=b"), "url = http://x/?a=b")
check("split_kv: no equals", ex_split_kv, ("comment", None), "  comment ")

check("snake_to_title", ex_snake_to_title, "Disk Usage Pct", "disk_usage_pct")
check("snake_to_title: one word", ex_snake_to_title, "Cpu", "cpu")

check("pad_ids", ex_pad_ids, ["001", "042", "007"], [1, 42, 7], 3)
check("pad_ids: too wide", ex_pad_ids, ["1234"], [1234], 3)

check("split_suffix", ex_split_suffix, ("backup.tar", "gz"), "backup.tar.gz")
check("split_suffix: no dot", ex_split_suffix, ("README", ""), "README")

summary()
