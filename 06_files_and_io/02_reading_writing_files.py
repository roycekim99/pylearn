"""
Reading and writing files with open()

open() is the low-level door to files. This lesson covers the mode string
('r', 'w', 'a', 'x', 'b', '+'), why `with` is non-negotiable, the three ways
to read (read/readlines/iterate), encoding and newline handling, append vs
the truncation danger of 'w', binary mode with seek/tell, and processing
large files line by line without loading them. You should know pathlib.

Why it matters: 'w' silently destroying a file and loading a 4 GB log into
memory are both one-character mistakes. Know the modes cold.
"""

import shutil
import tempfile
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

tmp = Path(tempfile.mkdtemp(prefix="pylearn_"))      # cleaned up at the end
log = tmp / "butler.log"

# ===========================================================================
# 1. Modes, and why `with`
# ===========================================================================
section("1. Modes, and why `with`")

note("mode   meaning                         if file exists   if missing",
     "'r'    read text (default)             read it          FileNotFoundError",
     "'w'    write text                      TRUNCATE to 0!   create",
     "'a'    append text                     keep, add at end create",
     "'x'    exclusive create                FileExistsError  create",
     "add 'b' for bytes instead of str; add '+' for read AND write.")

# `with` guarantees close() runs — on success, on exception, on early return.
# Without it the file stays open until the garbage collector gets around to
# it, and buffered writes may not have reached disk.
with open(log, "w", encoding="utf-8") as f:
    n = f.write("boot ok\n")        # write() returns the number of characters
    f.write("nfs mounted\n")
demo("n")
demo("f.closed")                    # the name f survives; the file is closed
demo("f.write('late')")             # ValueError: I/O operation on closed file

# ===========================================================================
# 2. 'w' truncates — the one-character disaster
# ===========================================================================
section("2. 'w' truncates — the one-character disaster")

demo("log.stat().st_size")
with open(log, "w", encoding="utf-8"):
    pass                            # opened for writing, wrote nothing...
demo("log.stat().st_size")          # ...and the content is gone
note("Opening with 'w' empties the file IMMEDIATELY, before you write.",
     "Use 'a' to add, 'x' to refuse to overwrite, or write to a temp file",
     "and rename (lesson 05).")
log.write_text("boot ok\nnfs mounted\nbutler up\n", encoding="utf-8")
demo("open(log, 'x')")              # FileExistsError protects you

# ===========================================================================
# 3. Three ways to read
# ===========================================================================
section("3. Three ways to read")

with open(log, encoding="utf-8") as f:
    whole = f.read()                # one big string — fine for small files
demo("whole")
with open(log, encoding="utf-8") as f:
    lines = f.readlines()           # list of lines, newlines KEPT
demo("lines")
# Best for anything that might be big: iterate. One line in memory at a time.
with open(log, encoding="utf-8") as f:
    for lineno, line in enumerate(f, start=1):
        print(f"    {lineno}: {line.rstrip()}")      # rstrip the trailing \n
# A file object is an iterator with a position. Reading twice needs seek(0).
with open(log, encoding="utf-8") as f:
    first = [ln.rstrip() for ln in f]
    second = [ln.rstrip() for ln in f]             # already at the end -> nothing
    f.seek(0)
    third = f.readline()                           # readline(): one line, or '' at EOF
demo("len(first), len(second), third")

# ===========================================================================
# 4. Append, and print() straight into a file
# ===========================================================================
section("4. Append, and print() straight into a file")

with open(log, "a", encoding="utf-8") as f:
    f.write("telegram connected\n")
    print("ollama ready", file=f)                  # print adds the newline for you
    f.writelines(["a\n", "b\n"])                   # writelines adds NOTHING between
demo("log.read_text(encoding='utf-8').splitlines()[-4:]")

# ===========================================================================
# 5. Encoding and newline handling
# ===========================================================================
section("5. Encoding and newline handling")

# Text mode does two translations: bytes<->str via encoding, and line
# endings via newline. Default newline=None means: on read, \r\n and \r
# become \n ('universal newlines'); on write, \n becomes os.linesep.
win = tmp / "windows.txt"
win.write_bytes(b"line1\r\nline2\r\n")
with open(win, encoding="utf-8") as f:
    demo("f.read()")                               # \r\n translated to \n
with open(win, encoding="utf-8", newline="") as f:
    demo("f.read()")                               # newline='' : no translation
note("newline='' is what the csv module demands (next lesson) so quoted",
     "fields containing line breaks survive intact.")
demo("win.read_text(encoding='ascii')")             # ascii is fine here...
(tmp / "utf.txt").write_text("café\n", encoding="utf-8")
demo("(tmp / 'utf.txt').read_text(encoding='ascii')")   # ...and here it is not

# ===========================================================================
# 6. Binary mode: bytes, seek and tell
# ===========================================================================
section("6. Binary mode: bytes, seek and tell")

blob = tmp / "sensor.bin"
with open(blob, "wb") as f:
    f.write(bytes(range(16)))                      # 16 bytes: 0x00..0x0f
with open(blob, "rb") as f:
    demo("f.read(4)")                              # read(n): at most n bytes
    demo("f.tell()")                               # current position
    f.seek(8)                                      # absolute position
    demo("f.read(2)")
    f.seek(-2, 2)                                  # 2 bytes before the end (whence=2)
    demo("f.read()")
    demo("f.read()")                               # b'' at EOF — the loop terminator
note("In text mode seek() only accepts 0 or values from tell(); character",
     "boundaries in UTF-8 are not fixed-width. Byte arithmetic needs 'rb'.")

# ===========================================================================
# 7. Large files: stream, never slurp
# ===========================================================================
section("7. Large files: stream, never slurp")

big = tmp / "big.log"
with open(big, "w", encoding="utf-8") as f:
    for i in range(20_000):
        f.write(f"2026-12-02 10:{i % 60:02d}:00 [{'ERROR' if i % 7 == 0 else 'INFO'}] msg {i}\n")
demo("big.stat().st_size // 1024")                 # KB on disk

# Counting matches by iterating: constant memory no matter the file size.
errors = 0
with open(big, encoding="utf-8") as f:
    for line in f:
        if "[ERROR]" in line:
            errors += 1
demo("errors")
with open(big, encoding="utf-8") as f:
    demo("sum(1 for _ in f)")                      # line count idiom

# Binary files in fixed chunks — the pattern for hashing or copying.
def chunks(path, size=64 * 1024):
    with open(path, "rb") as f:
        while chunk := f.read(size):               # walrus: read until b''
            yield chunk
demo("sum(len(c) for c in chunks(big))")
note("read() with no argument on a 4 GB file tries to allocate 4 GB.",
     "Iterate lines, or read fixed chunks. Both are O(1) memory.")

shutil.rmtree(tmp)


def _with_file(content, fn, *args, binary=False):
    """Create a temp file with content, call fn(path, *args), clean up."""
    d = Path(tempfile.mkdtemp(prefix="pylearn_ex_"))
    path = d / "data"
    if binary:
        path.write_bytes(content)
    else:
        path.write_text(content, encoding="utf-8")
    try:
        return fn(path, *args)
    finally:
        shutil.rmtree(d)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_count_lines(path) -> int:
    """
    Return the number of lines in the text file at `path` WITHOUT reading
    the whole file into memory (iterate it). 'a\\nb\\nc\\n' -> 3; '' -> 0;
    a last line with no trailing newline still counts: 'a\\nb' -> 2.
    """
    todo()


def ex_head(path, n: int) -> list:
    """
    Return the first n lines of the file, newlines stripped. Stop reading
    once you have n lines (do not readlines() the whole file). If the file
    has fewer than n lines return them all. 'a\\nb\\nc\\n', 2 -> ['a', 'b'].
    """
    todo()


def ex_append_line(path, text: str) -> int:
    """
    Append text plus a newline to the file (create it if missing) and return
    the total number of lines in the file afterwards. Called twice on an
    empty file with 'x' then 'y' it returns 1 then 2.
    """
    todo()


def ex_copy_binary(src, dst, chunk_size: int = 4096) -> int:
    """
    Copy src to dst in binary chunks of chunk_size bytes (never read the
    whole file at once) and return the number of bytes copied.
    Hint: while chunk := f.read(chunk_size).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("count_lines", lambda: _with_file("a\nb\nc\n", ex_count_lines), 3)
check("count_lines: empty", lambda: _with_file("", ex_count_lines), 0)
check("count_lines: no trailing newline", lambda: _with_file("a\nb", ex_count_lines), 2)

check("head", lambda: _with_file("a\nb\nc\n", ex_head, 2), ["a", "b"])
check("head: short file", lambda: _with_file("only\n", ex_head, 5), ["only"])

def _append_twice(path):
    return (ex_append_line(path, "x"), ex_append_line(path, "y"),
            path.read_text(encoding="utf-8"))
check("append_line", lambda: _with_file("", _append_twice), (1, 2, "x\ny\n"))

def _copy_check(src):
    dst = src.with_name("copy")
    payload = b"\x00\xff" * 5000
    n = ex_copy_binary(src, dst)
    return (n, dst.read_bytes() == payload)
check("copy_binary", lambda: _with_file(b"\x00\xff" * 5000, _copy_check, binary=True), (10000, True))

summary()
