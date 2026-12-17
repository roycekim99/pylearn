"""
Unicode and bytes: str is code points, bytes is bytes

A str is a sequence of Unicode code points. A bytes object is a sequence of
integers 0-255. The bridge between them is an *encoding*, and UTF-8 is the
one you want. This lesson covers encode/decode, the errors= handlers,
why len('👍🏽') is not 1, ord/chr, normalization with unicodedata, bytes
literals, bytearray, and why open() needs encoding=. You should know
basic string indexing and the `with open(...)` shape.

Why it matters: 'UnicodeDecodeError: byte 0xe9' and mojibake like 'cafÃ©'
are the two most common text bugs in scripts that read real-world files.
"""

import tempfile
import unicodedata
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A str is code points; len counts code points, not glyphs
# ===========================================================================
section("1. A str is code points; len counts code points, not glyphs")

demo("ord('A'), ord('é'), ord('€')")     # ord: character -> code point (an int)
demo("chr(0x1F44D)")                     # chr: code point -> character
demo("'\\u00e9', '\\N{EURO SIGN}'")      # escapes: \u hex, \N{name}
demo("len('café')")                      # 4 code points (precomposed é)
demo("len('cafe\\u0301')")               # 5: 'e' + COMBINING ACUTE ACCENT
demo("'café' == 'cafe\\u0301'")          # look identical, compare unequal!
demo("len('👍')")                         # 1 code point...
demo("len('👍🏽')")                         # ...plus a skin-tone modifier = 2
demo("len('🇰🇷')")                         # a flag is two 'regional indicator' letters
demo("len('👨‍👩‍👧')")                       # family: people joined by ZERO WIDTH JOINER
note("What a human calls 'one character' (a grapheme cluster) can be several",
     "code points. len() and slicing work on code points. Keep that in mind",
     "when you truncate user text — you can cut a flag in half.")
demo("unicodedata.name('é')")
demo("unicodedata.category('é'), unicodedata.category('\\u0301')")   # Ll letter, Mn mark

# ===========================================================================
# 2. bytes: integers 0-255, immutable; bytearray is the mutable twin
# ===========================================================================
section("2. bytes: integers 0-255, immutable; bytearray is the mutable twin")

b = b"storage-01\n"
demo("b")
demo("type(b), len(b)")
demo("b[0]")                     # indexing gives an INT, not a 1-byte bytes
demo("b[0:1]")                   # slicing gives bytes
demo("list(b)")
demo("bytes([104, 105])")        # construct from ints
demo("b'caf\\xc3\\xa9'")          # non-ASCII in a bytes literal: \x escapes only
demo("b'café'")                  # SyntaxError: literals may only contain ASCII
demo("b.upper(), b.split(), b.startswith(b'st')")   # most str methods exist on bytes
demo("b'abc' + 'def'")           # TypeError: no silent mixing of bytes and str
demo("str(b'abc')")              # NOT decoding! you get the repr "b'abc'" — classic bug
demo("b'abc'.decode()")          # this is decoding

ba = bytearray(b"storage")
ba[0] = ord("S")                 # bytearray is mutable, element-wise ints
ba.extend(b"-01")
demo("ba, bytes(ba)")
demo("bytes.fromhex('68 76'), b'hv-01'.hex(), b'hv-01'.hex(':')")

# ===========================================================================
# 3. encode and decode: the bridge, and why UTF-8
# ===========================================================================
section("3. encode and decode: the bridge, and why UTF-8")

s = "café €5"
demo("s.encode('utf-8')")        # é -> 2 bytes, € -> 3 bytes
demo("s.encode('utf-16')")       # BOM + 2 bytes per char here
demo("s.encode('latin-1')")      # UnicodeEncodeError: € does not exist in latin-1
demo("len(s), len(s.encode('utf-8'))")
demo("s.encode('utf-8').decode('utf-8') == s")   # round trip
note("UTF-8: ASCII stays 1 byte, any code point fits, no byte-order issues,",
     "and it is the web/Linux default. Use it unless a spec says otherwise.")

# Mojibake: bytes decoded with the wrong codec. Nothing crashes — the text
# is just wrong. 'Ã©' is the signature of UTF-8 read as latin-1 / cp1252.
raw = "café".encode("utf-8")
demo("raw.decode('latin-1')")
demo("raw.decode('ascii')")      # UnicodeDecodeError: byte 0xc3 in position 3

# ===========================================================================
# 4. errors= handlers: decide what happens to bad bytes
# ===========================================================================
section("4. errors= handlers: decide what happens to bad bytes")

bad = b"caf\xe9 au lait"         # latin-1 é where UTF-8 was promised
demo("bad.decode('utf-8', errors='strict')")      # the default: raise
demo("bad.decode('utf-8', errors='replace')")     # U+FFFD replacement char
demo("bad.decode('utf-8', errors='ignore')")      # silently drop (data loss)
demo("bad.decode('utf-8', errors='backslashreplace')")   # keep an escape you can see
demo("'日本'.encode('ascii', errors='xmlcharrefreplace')")  # for HTML output
demo("'日本'.encode('ascii', errors='namereplace')")
note("errors='surrogateescape' round-trips undecodable bytes losslessly; it is",
     "what Python uses for filenames and sys.argv on POSIX systems.")

# ===========================================================================
# 5. Normalization: make 'equal-looking' text compare equal
# ===========================================================================
section("5. Normalization: make 'equal-looking' text compare equal")

a, b2 = "café", "café"
demo("a == b2")
demo("unicodedata.normalize('NFC', b2) == a")     # NFC: compose -> shortest form
demo("len(unicodedata.normalize('NFD', a))")      # NFD: decompose
demo("unicodedata.normalize('NFKC', 'ﬁle ²')")    # NFKC also folds compatibility chars
note("For case-insensitive, accent-tolerant comparison of user input:",
     "  normalize('NFKC', s).casefold()",
     "Store what the user typed; normalize only for comparing and searching.")
# Strip accents: decompose, then drop combining marks (category Mn).
decomposed = unicodedata.normalize("NFD", "crème brûlée")
demo("''.join(c for c in decomposed if unicodedata.category(c) != 'Mn')")

# ===========================================================================
# 6. Files: text mode needs an encoding; binary mode gives you bytes
# ===========================================================================
section("6. Files: text mode needs an encoding; binary mode gives you bytes")

# open() in text mode decodes for you, using locale.getencoding() unless you
# say otherwise. That is UTF-8 on macOS/Linux but often cp1252 on Windows —
# so the SAME script reads a file differently on a colleague's laptop.
# Always pass encoding='utf-8'. (PEP 686: UTF-8 becomes the default in 3.15.)
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "menu.txt"
    path.write_bytes("café\n".encode("utf-8"))          # write raw bytes
    demo("path.read_bytes()")                            # 'rb' view: 6 bytes
    demo("path.read_text(encoding='utf-8')")             # decoded correctly
    demo("path.read_text(encoding='latin-1')")           # mojibake, no error
    demo("path.read_text(encoding='ascii')")             # UnicodeDecodeError
    # Files from Windows tools sometimes start with a BOM (EF BB BF).
    path.write_bytes(b"\xef\xbb\xbfhost\n")
    demo("path.read_text(encoding='utf-8')[:1]")         # BOM survives as ﻿
    demo("path.read_text(encoding='utf-8-sig')[:1]")     # utf-8-sig strips it
    demo("path.stat().st_size")                          # size in BYTES, always
note("Rule of thumb: bytes at the edges (files, sockets, subprocess), str",
     "inside your program. Decode as early and encode as late as possible.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_utf8_size(s: str) -> int:
    """
    Return how many BYTES s takes when encoded as UTF-8.
    ex_utf8_size('héllo') -> 6; ex_utf8_size('') -> 0; ex_utf8_size('€') -> 3.
    """
    todo()


def ex_safe_decode(data: bytes) -> str:
    """
    Decode data as UTF-8, replacing any undecodable byte with the Unicode
    replacement character U+FFFD instead of raising.
    ex_safe_decode(b'caf\\xe9') -> 'caf\\ufffd'; valid input decodes normally.
    """
    todo()


def ex_same_text(a: str, b: str) -> bool:
    """
    True if a and b are the same text ignoring case AND Unicode composition
    differences. ex_same_text('Café', 'cafe\\u0301') -> True;
    ex_same_text('storage-01', 'storage-02') -> False.
    Hint: unicodedata.normalize('NFC', ...) then casefold().
    """
    todo()


def ex_hexdump_line(data: bytes) -> str:
    """
    Return the bytes as space-separated two-digit lowercase hex.
    ex_hexdump_line(b'Hi!') -> '48 69 21'; ex_hexdump_line(b'') -> ''.
    Hint: bytes.hex() takes a separator argument, or use f'{byte:02x}'.
    """
    todo()


def ex_strip_accents(s: str) -> str:
    """
    Remove accents: 'crème brûlée' -> 'creme brulee', 'storage-01' -> 'storage-01'.
    Hint: NFD decomposition splits 'è' into 'e' + a combining mark whose
    unicodedata.category() is 'Mn'. Drop those and you are done.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("utf8_size", ex_utf8_size, 6, "héllo")
check("utf8_size: empty", ex_utf8_size, 0, "")
check("utf8_size: euro", ex_utf8_size, 3, "€")

check("safe_decode: bad byte", ex_safe_decode, "caf�", b"caf\xe9")
check("safe_decode: valid", ex_safe_decode, "café", "café".encode("utf-8"))

check("same_text: composed vs decomposed", ex_same_text, True, "Café", "café")
check("same_text: different", ex_same_text, False, "storage-01", "storage-02")

check("hexdump_line", ex_hexdump_line, "48 69 21", b"Hi!")
check("hexdump_line: empty", ex_hexdump_line, "", b"")

check("strip_accents", ex_strip_accents, "creme brulee", "crème brûlée")
check("strip_accents: plain", ex_strip_accents, "storage-01", "storage-01")

summary()
