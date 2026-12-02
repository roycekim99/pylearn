"""
pathlib: paths as objects, not strings

pathlib.Path replaces the os.path string juggling you see in old code. This
lesson covers building paths with /, taking them apart (name/stem/suffix/
parent), asking questions (exists/is_file/is_dir), making directories with
mkdir(parents=True, exist_ok=True), listing with glob/rglob, read_text /
write_text, home() / cwd() / resolve(), and the os.path equivalents so you
can read older code. You should know strings and `with` basics.

Why it matters: almost every script touches the filesystem, and most
path bugs (double slashes, missing parents, wrong cwd) vanish with Path.
"""

import os
import shutil
import tempfile
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Building paths with / and taking them apart
# ===========================================================================
section("1. Building paths with / and taking them apart")

p = Path("/mnt/vault/logs") / "butler" / "2026-12-02.log"
demo("p")                        # a PosixPath (WindowsPath on Windows)
demo("str(p)")                   # the plain string when an old API wants one
demo("p.name")                   # last component
demo("p.stem, p.suffix")         # name split at the LAST dot
demo("Path('a.tar.gz').suffixes")
demo("p.parent")
demo("p.parent.parent")
demo("list(p.parents)[:2]")      # all ancestors, nearest first
demo("p.parts")
demo("p.with_suffix('.gz')")     # swap the suffix
demo("p.with_name('today.log')")
demo("p.with_stem('archive')")   # 3.9+
# Surprise: joining an ABSOLUTE path throws away everything before it.
demo("Path('/mnt/vault') / '/etc/hosts'")
demo("Path('a') / 'b' == 'a/b'")      # Paths never equal strings
demo("Path('a') / 'b' == Path('a/b')")  # Paths equal Paths

# ===========================================================================
# 2. Where am I? home, cwd, absolute, resolve
# ===========================================================================
section("2. Where am I? home, cwd, absolute, resolve")

demo("Path.home().name")
demo("Path.cwd().is_absolute()")
demo("Path('logs/x.log').is_absolute()")
demo("Path('~/notes').expanduser().is_absolute()")   # ~ is NOT expanded automatically
demo("Path('a/../b').resolve().name")  # resolve: absolute, symlinks and .. collapsed
note("A relative Path is relative to the process's cwd, not to your script.",
     "To find files next to your script use Path(__file__).parent.")
demo("Path(__file__).parent.name")

# ===========================================================================
# 3. Create, test, read, write
# ===========================================================================
section("3. Create, test, read, write")

# Everything written in this lesson goes in a temporary directory that is
# deleted at the end. Lesson 05 explains TemporaryDirectory in detail.
tmp = Path(tempfile.mkdtemp(prefix="pylearn_"))
logs = tmp / "logs" / "butler"
demo("logs.exists()")
# mkdir alone fails if the parent is missing, and fails if it already exists:
demo("logs.mkdir()")                                  # FileNotFoundError (no parent)
demo("logs.mkdir(parents=True, exist_ok=True)")       # the incantation you want
demo("logs.mkdir(parents=True)")                      # FileExistsError without exist_ok
demo("logs.is_dir()")

today = logs / "2026-12-02.log"
demo("today.write_text('boot ok\\nnfs mounted\\n', encoding='utf-8')")   # returns chars written
demo("today.exists(), today.is_file(), today.is_dir()")
demo("today.read_text(encoding='utf-8').splitlines()")
demo("today.stat().st_size")                          # bytes
demo("(logs / 'missing.log').read_text()")            # FileNotFoundError
(logs / "empty.log").touch()                          # create empty / update mtime
note("read_text/write_text open and close the file for you. For line-by-line",
     "or streaming work use open() — next lesson.")

# ===========================================================================
# 4. Listing: iterdir, glob, rglob
# ===========================================================================
section("4. Listing: iterdir, glob, rglob")

for name in ["2026-12-01.log", "2026-11-30.log", "notes.txt"]:
    (logs / name).write_text("x", encoding="utf-8")
(logs / "old").mkdir()
(logs / "old" / "2025-01-01.log").write_text("ancient", encoding="utf-8")

demo("sorted(x.name for x in logs.iterdir())")       # children, files AND dirs, any order
demo("sorted(x.name for x in logs.glob('*.log'))")   # this directory only
demo("sorted(x.name for x in logs.rglob('*.log'))")  # recursive
demo("sorted(x.name for x in logs.glob('2026-1[12]-*.log'))")   # [] char classes work
demo("len(list(tmp.glob('**/*.log')))")              # ** inside glob == rglob
demo("max(logs.glob('*.log'), key=lambda f: f.stat().st_size).name")
note("glob returns a generator in arbitrary order — always sorted() it when",
     "order matters (and it usually does for reproducible output).")

# ===========================================================================
# 5. Rename, delete
# ===========================================================================
section("5. Rename, delete")

moved = today.rename(logs / "latest.log")             # returns the new Path
demo("moved.name, today.exists()")
demo("(logs / 'empty.log').unlink()")                 # delete a file
demo("(logs / 'empty.log').unlink()")                 # again -> FileNotFoundError
demo("(logs / 'empty.log').unlink(missing_ok=True)")  # 3.8+: quiet
demo("logs.rmdir()")                                  # only works on EMPTY dirs
shutil.rmtree(tmp)                                    # recursive delete; lesson 05
demo("tmp.exists()")

# ===========================================================================
# 6. Reading old code: os.path equivalents
# ===========================================================================
section("6. Reading old code: os.path equivalents")

note("os.path.join(a, b)         ->  Path(a) / b",
     "os.path.exists(p)          ->  Path(p).exists()",
     "os.path.basename(p)        ->  Path(p).name",
     "os.path.splitext(p)[1]     ->  Path(p).suffix",
     "os.path.dirname(p)         ->  Path(p).parent",
     "os.path.abspath(p)         ->  Path(p).resolve()",
     "os.listdir(d)              ->  [x.name for x in Path(d).iterdir()]",
     "os.makedirs(d, exist_ok=1) ->  Path(d).mkdir(parents=True, exist_ok=True)",
     "open(os.path.join(d, f))   ->  open(Path(d) / f)   # open accepts Path")
demo("os.path.join('/mnt', 'vault', 'x.log')")
demo("os.fspath(Path('/tmp/x'))")       # the protocol: any os.PathLike -> str
note("Most stdlib functions accept Path objects directly (they call os.fspath).",
     "A few third-party libraries still want str(path).")


# ---- helpers for the exercises: build a throwaway directory tree ----------
def _make_tree(files: dict) -> Path:
    """files maps 'relative/path.ext' -> content. Returns the temp root."""
    root = Path(tempfile.mkdtemp(prefix="pylearn_ex_"))
    for rel, content in files.items():
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    return root


def _with_tree(files: dict, fn):
    """Run fn(root) inside a temp tree and clean up afterwards."""
    root = _make_tree(files)
    try:
        return fn(root)
    finally:
        shutil.rmtree(root)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_change_ext(path: str, new_ext: str) -> str:
    """
    Return the path with its LAST extension replaced; new_ext comes without
    a dot. ex_change_ext('logs/app.log', 'txt') -> 'logs/app.txt'
    ex_change_ext('a/archive.tar.gz', 'zst') -> 'a/archive.tar.zst'
    Return a str. Hint: Path.with_suffix.
    """
    todo()


def ex_count_py_files(root) -> int:
    """
    Count *.py files under root RECURSIVELY (root is a Path).
    Given a tree with src/a.py, src/pkg/b.py, README.md -> 2. Empty tree -> 0.
    """
    todo()


def ex_largest_file(root) -> str:
    """
    Return the NAME (not path) of the largest regular file directly inside
    root (not recursive). Hint: iterdir, is_file, stat().st_size, max(key=).
    """
    todo()


def ex_ensure_dir(path) -> bool:
    """
    Make sure `path` (a Path) exists as a directory, creating missing parents.
    Return True if it had to be created, False if it already existed.
    Calling it twice on the same path must not raise.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("change_ext", ex_change_ext, "logs/app.txt", "logs/app.log", "txt")
check("change_ext: double suffix", ex_change_ext, "a/archive.tar.zst", "a/archive.tar.gz", "zst")

check("count_py_files", lambda: _with_tree(
    {"src/a.py": "", "src/pkg/b.py": "", "README.md": ""}, ex_count_py_files), 2)
check("count_py_files: empty", lambda: _with_tree({}, ex_count_py_files), 0)

check("largest_file", lambda: _with_tree(
    {"small.log": "x", "big.log": "x" * 50, "mid.log": "x" * 10, "sub/huge.log": "x" * 999},
    ex_largest_file), "big.log")

def _ensure_twice(root):
    target = root / "a" / "b" / "c"
    first = ex_ensure_dir(target)
    second = ex_ensure_dir(target)
    return (first, second, target.is_dir())

check("ensure_dir: creates then no-ops", lambda: _with_tree({}, _ensure_twice), (True, False, True))

summary()
