"""
Context managers and resources: with, tempfile, shutil, scandir

Files, locks, sockets and temp directories all need cleanup, and `with`
is how Python guarantees it. This lesson shows what `with` expands to,
several contexts in one statement, contextlib.suppress, the tempfile
module (TemporaryDirectory / NamedTemporaryFile / mkdtemp), shutil for
copy/move/rmtree, os.scandir for fast listings, the atomic-write recipe,
and a word on file locks. Writing your OWN context manager is chapter 12.

Why it matters: a script that leaks file handles or leaves half-written
files behind works on your laptop and fails at 3 a.m. on the server.
"""

import contextlib
import os
import shutil
import tempfile
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. What `with` actually does
# ===========================================================================
section("1. What `with` actually does")

# with EXPR as NAME:            is roughly:
#     BODY                          mgr = EXPR
#                                   NAME = mgr.__enter__()
#                                   try:
#                                       BODY
#                                   finally:
#                                       mgr.__exit__(exc_type, exc, tb)
# For files __exit__ calls close(). The finally means it runs even if BODY
# raises, returns, breaks or continues.
tmp = Path(tempfile.mkdtemp(prefix="pylearn_"))
p = tmp / "a.txt"
p.write_text("alpha\n", encoding="utf-8")

def risky_read(path):
    with open(path, encoding="utf-8") as f:
        return int(f.read())          # raises ValueError — f is STILL closed

demo("risky_read(p)")
# Compare the hand-written version — this is what `with` saves you from:
f = open(p, encoding="utf-8")
try:
    first = f.readline()
finally:
    f.close()
demo("first, f.closed")
note("Any object with __enter__/__exit__ is a *context manager*: files, locks,",
     "sockets, database transactions, TemporaryDirectory, and your own (ch 12).")

# ===========================================================================
# 2. Several contexts in one with
# ===========================================================================
section("2. Several contexts in one with")

q = tmp / "b.txt"
with open(p, encoding="utf-8") as src, open(q, "w", encoding="utf-8") as dst:
    dst.write(src.read().upper())
demo("q.read_text(encoding='utf-8')")
# 3.10+: parenthesised form for long lists — note the trailing comma style.
with (
    open(p, encoding="utf-8") as src,
    open(q, "a", encoding="utf-8") as dst,
):
    dst.write(src.read())
demo("q.read_text(encoding='utf-8')")
note("Contexts exit in REVERSE order (dst closes before src), like nested withs.")

# ===========================================================================
# 3. contextlib.suppress: 'ignore this one error' without try/except
# ===========================================================================
section("3. contextlib.suppress: 'ignore this one error' without try/except")

demo("(tmp / 'nope').unlink()")                  # FileNotFoundError
with contextlib.suppress(FileNotFoundError):
    (tmp / "nope").unlink()                        # swallowed
    print("    this line is NOT reached if unlink raised")
print("    after suppress")
note("suppress is for errors you truly do not care about. If you would log",
     "it, use try/except (chapter 07). Never suppress Exception.")

# ===========================================================================
# 4. tempfile: scratch space that cleans itself
# ===========================================================================
section("4. tempfile: scratch space that cleans itself")

with tempfile.TemporaryDirectory(prefix="scratch_") as d:
    work = Path(d) / "work.txt"
    work.write_text("temporary", encoding="utf-8")
    demo("work.exists()")
    demo("Path(d).name.startswith('scratch_')")
demo("work.exists()")                            # gone with the directory

# NamedTemporaryFile: a real file on disk you can hand to other programs.
with tempfile.NamedTemporaryFile("w+", suffix=".log", delete=True, encoding="utf-8") as tf:
    tf.write("hello\n")
    tf.flush()                                    # push the buffer to disk before others read
    demo("Path(tf.name).read_text(encoding='utf-8')")
demo("Path(tf.name).exists()")                   # deleted on close
note("delete_on_close=False (3.12+) lets you close the file, let another",
     "process use it, and still have it removed when the with block ends.")
demo("tempfile.gettempdir() == str(Path(tempfile.gettempdir()))")
keep = tempfile.mkdtemp()                         # mkdtemp/mkstemp: YOU clean up
demo("Path(keep).is_dir()")
shutil.rmtree(keep)

# ===========================================================================
# 5. shutil: copy, move, delete trees, disk usage
# ===========================================================================
section("5. shutil: copy, move, delete trees, disk usage")

src = tmp / "conf"
src.mkdir()
(src / "monitor.toml").write_text("debug = true\n", encoding="utf-8")
demo("shutil.copy(src / 'monitor.toml', tmp / 'copy.toml').name")   # content + permissions
demo("shutil.copy2(src / 'monitor.toml', tmp / 'copy2.toml').name") # also timestamps
demo("shutil.copyfile(src / 'monitor.toml', tmp / 'copy3.toml')")   # content only, needs a FILE dst
demo("shutil.copytree(src, tmp / 'conf_backup').name")
demo("shutil.move(str(tmp / 'copy3.toml'), str(tmp / 'moved.toml'))")   # rename, or copy+delete across disks
demo("sorted(x.name for x in tmp.iterdir())")
demo("shutil.rmtree(tmp / 'conf_backup')")       # recursive delete — NO confirmation
demo("shutil.rmtree(tmp / 'conf_backup')")       # FileNotFoundError the second time
demo("shutil.rmtree(tmp / 'conf_backup', ignore_errors=True)")
demo("shutil.disk_usage('/').total > 0")
demo("shutil.which('python3') is not None")      # locate an executable on PATH
note("rmtree deletes everything under a path. Build the path from a variable",
     "you have printed first. Never rmtree(Path.home()) by accident.")

# ===========================================================================
# 6. os.scandir: fast directory walks
# ===========================================================================
section("6. os.scandir: fast directory walks")

# Path.iterdir() gives Paths; os.scandir() gives DirEntry objects that CACHE
# is_file()/is_dir()/stat() from the directory read — far fewer syscalls on
# big trees. os.walk() is built on it.
with os.scandir(tmp) as it:
    entries = sorted((e.name, e.is_file()) for e in it)
demo("entries[:3]")
total = 0
for dirpath, dirnames, filenames in os.walk(tmp):
    total += sum(os.path.getsize(os.path.join(dirpath, n)) for n in filenames)
demo("total > 0")
demo("sum(f.stat().st_size for f in tmp.rglob('*') if f.is_file()) == total")
note("Path.rglob reads nicest; os.scandir/os.walk are the fast path when a",
     "tree has 100k files. Both appear in real code.")

# ===========================================================================
# 7. Atomic writes, and the word on locks
# ===========================================================================
section("7. Atomic writes, and the word on locks")

# Writing config with 'w' leaves a half-written file if the process dies
# mid-write. Recipe: write a sibling temp file, then os.replace() — which is
# atomic on POSIX, so readers see either the old or the new file, never half.
def atomic_write(path: Path, text: str) -> None:
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".tmp_", suffix=path.suffix)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp_name, path)                   # the atomic step
    except BaseException:
        os.unlink(tmp_name)                          # never leave the temp behind
        raise

target = tmp / "state.json"
atomic_write(target, '{"ok": true}\n')
demo("target.read_text(encoding='utf-8')")
demo("[n for n in os.listdir(tmp) if n.startswith('.tmp_')]")   # no leftovers
note("File LOCKS: the stdlib has fcntl.flock (Unix) and msvcrt.locking (Windows)",
     "but nothing portable. For cross-process locking use the third-party",
     "`filelock` package, or a database. Chapter 16 covers threading.Lock.")
shutil.rmtree(tmp)


def _with_dir(fn):
    d = Path(tempfile.mkdtemp(prefix="pylearn_ex_"))
    try:
        return fn(d)
    finally:
        shutil.rmtree(d)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_read_or_default(path, default: str) -> str:
    """
    Return the UTF-8 text of the file at path, or `default` if the file
    does not exist. Use contextlib.suppress or a try/except — either way
    the file must be closed afterwards (use with / read_text).
    """
    todo()


def ex_atomic_write(path, text: str) -> None:
    """
    Write text to path atomically: write to a temporary file in the SAME
    directory, then os.replace() it over path. After the call, path holds
    text and no temp file is left in the directory.
    Hint: tempfile.mkstemp(dir=path.parent) + os.fdopen.
    """
    todo()


def ex_dir_size(root) -> int:
    """
    Return the total size in bytes of all regular files under root,
    recursively. Empty directory -> 0. Hint: os.scandir recursion, os.walk,
    or Path.rglob — your choice.
    """
    todo()


def ex_backup_copy(path):
    """
    Copy the file at path to a sibling named '<name>.bak' (so 'a/conf.toml'
    -> 'a/conf.toml.bak'), preserving timestamps (shutil.copy2), and return
    the new Path. Overwrite any existing .bak.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _read_or_default_check(d):
    (d / "present.txt").write_text("here", encoding="utf-8")
    return (ex_read_or_default(d / "present.txt", "x"), ex_read_or_default(d / "absent.txt", "x"))
check("read_or_default", lambda: _with_dir(_read_or_default_check), ("here", "x"))

def _atomic_check(d):
    target = d / "state.json"
    target.write_text("old", encoding="utf-8")
    ex_atomic_write(target, "new")
    return (target.read_text(encoding="utf-8"), sorted(x.name for x in d.iterdir()))
check("atomic_write: content + no leftovers", lambda: _with_dir(_atomic_check), ("new", ["state.json"]))

def _dir_size_check(d):
    (d / "a.bin").write_bytes(b"x" * 100)
    (d / "sub" / "deep").mkdir(parents=True)
    (d / "sub" / "deep" / "b.bin").write_bytes(b"y" * 23)
    return ex_dir_size(d)
check("dir_size", lambda: _with_dir(_dir_size_check), 123)
check("dir_size: empty", lambda: _with_dir(ex_dir_size), 0)

def _backup_check(d):
    src = d / "conf.toml"
    src.write_text("debug = true\n", encoding="utf-8")
    bak = ex_backup_copy(src)
    return (bak.name, bak.read_text(encoding="utf-8") == src.read_text(encoding="utf-8"),
            int(bak.stat().st_mtime) == int(src.stat().st_mtime))
check("backup_copy", lambda: _with_dir(_backup_check), ("conf.toml.bak", True, True))

summary()
