"""
Where does that module live? Layout, lazy imports, reload

Three practical skills: (1) find out where any module comes from and whether
it is built-in, stdlib, third-party or your own; (2) lay out a project so
imports work the same in tests, scripts and after installation; (3) use
dynamic and lazy imports deliberately and know why `importlib.reload` is a
trap. You should know lessons 01–03 of this chapter. In real code, "which
copy of this module am I running?" is the first question in half of all
import bugs.
"""

import atexit
import importlib
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# Python caches compiled bytecode in __pycache__/ and trusts it as long as the
# source file's mtime (1-second resolution!) and size are unchanged. This
# lesson rewrites files within the same second, sometimes with the same byte
# length, which would make a reload silently use the STALE bytecode. Turning
# the cache off for this process is the honest fix (equivalent to `python -B`).
sys.dont_write_bytecode = True

# ===========================================================================
# 1. Where does a module come from?
# ===========================================================================
section("1. Where does a module come from?")

import json, tempfile as tf  # noqa: E401

# Four kinds of module, told apart by __file__ and two sys tuples.
demo("sys.__file__")                           # built-in: compiled INTO the interpreter
demo("'sys' in sys.builtin_module_names")
demo("json.__file__.rsplit('/', 3)[-3:]")      # stdlib: under <prefix>/lib/pythonX.Y
demo("'json' in sys.stdlib_module_names")      # 3.10+: the official stdlib name list
demo("len(sys.stdlib_module_names)")
demo("'site-packages' in tf.__file__")         # third-party would be True
import toolkit
demo("Path(toolkit.__file__).parent.name")     # local: found via PYTHONPATH / script dir

# From a shell, the one-liner everyone ends up typing:
#     python -c "import x; print(x.__file__)"
# Run it for real (child interpreter, same python):
sys.stdout.flush()
out = subprocess.run([sys.executable, "-c", "import json; print(json.__file__)"],
                     capture_output=True, text=True)
demo("out.stdout.strip().endswith('json/__init__.py')")
note("Also useful:  python -m site   (prints sys.path and site-packages dirs)",
     "              python -X importtime -c 'import x'   (who is slow to import)")

# ===========================================================================
# 2. Project layout: flat vs src
# ===========================================================================
section("2. Project layout: flat vs src")

note("FLAT layout                 SRC layout (recommended for anything you install)",
     "myproj/                     myproj/",
     "  pyproject.toml              pyproject.toml",
     "  labmon/                     src/",
     "    __init__.py                 labmon/",
     "    cli.py                        __init__.py",
     "  tests/                          cli.py",
     "    test_cli.py                 tests/",
     "                                  test_cli.py")
note("Why src/: with the flat layout, running tests from the repo root puts",
     "`labmon/` on sys.path[0], so `import labmon` silently picks up the WORKING",
     "COPY even if the installed one is broken or missing. With src/ there is",
     "nothing importable at the root; you MUST `pip install -e .`, and tests",
     "exercise exactly what a user would get. Tests live in tests/, named",
     "test_*.py, run with `python -m pytest` (Chapter 15).")

# ===========================================================================
# 3. __init__.py re-exports: the public face of a package
# ===========================================================================
section("3. __init__.py re-exports: the public face of a package")

root = Path(tempfile.mkdtemp(prefix="pylearn_layout_"))
(root / "labmon").mkdir()
(root / "labmon" / "_core.py").write_text(      # underscore module: implementation detail
    "def uptime(h):\n    return f'{h}: up 3d'\n"
    "def _parse(x):\n    return x\n"
)
(root / "labmon" / "__init__.py").write_text(
    "from ._core import uptime as uptime   # `as uptime` = explicit re-export (type checkers like it)\n"
    "__all__ = ['uptime']\n"
)
sys.path.insert(0, str(root))
importlib.invalidate_caches()
import labmon
demo("labmon.uptime('storage-01')")                   # users never see _core
demo("labmon.__all__")
note("Keep __init__.py small: re-exports, __version__, maybe a docstring.",
     "Heavy work there slows down EVERY import of any submodule.")

# ===========================================================================
# 4. Lazy imports: import inside the function
# ===========================================================================
section("4. Lazy imports: import inside the function")

# A top-level import runs at startup whether or not the feature is used.
# Importing inside the function defers the cost until first call, and the
# sys.modules cache makes every later call cheap. Pick a module that is not
# loaded yet so you can watch it appear:
demo("'colorsys' in sys.modules")


def to_hex(h, s, v):
    import colorsys                             # runs once, cached after that
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


demo("to_hex(0.33, 1, 1)")
demo("'colorsys' in sys.modules")
t0 = time.perf_counter(); to_hex(0.5, 1, 1); dt = time.perf_counter() - t0
demo("dt < 0.001")                              # second call: no import cost
note("Use lazy imports for heavy optional deps (numpy, matplotlib), CLI",
     "subcommands, and to break import cycles. Don't use them to hide",
     "missing dependencies: fail early at startup when the dep is required.")

# ===========================================================================
# 5. Dynamic imports and the reload trap
# ===========================================================================
section("5. Dynamic imports and the reload trap")

# importlib.import_module takes a STRING: plugin tables, config-driven backends.
BACKENDS = {"json": "json", "pickle": "pickle"}
loader = importlib.import_module(BACKENDS["json"])
demo("loader.dumps({'ok': True})")
# "module:attr" strings are the convention for entry points (pyproject [project.scripts]).
mod_name, _, attr = "os.path:basename".partition(":")
demo("getattr(importlib.import_module(mod_name), attr)('/etc/hosts')")

# reload() re-runs the module body into the SAME module object. Three traps:
(root / "live.py").write_text("VERSION = 1\nclass Reading:\n    unit = 'C'\n")
importlib.invalidate_caches()
import live
from live import VERSION                        # trap 1: a from-import is a COPY of the name
old_reading = live.Reading()                    # trap 2: instances keep the OLD class
(root / "live.py").write_text("VERSION = 2\nclass Reading:\n    unit = 'F'\n")
importlib.reload(live)
demo("live.VERSION")
demo("VERSION")                                 # still 1 — nobody rebinds your copy
demo("old_reading.unit")                        # still 'C' — old class object lives on
demo("type(old_reading) is live.Reading")       # False: two different classes now
note("Trap 3: names deleted from the file SURVIVE a reload (seen in lesson 01).",
     "Trap 4: the stale-.pyc problem described at the top of this file.",
     "reload is for REPL tinkering. In programs, restart the process instead;",
     "tools like `watchfiles`/`uvicorn --reload` do exactly that.")

for name in ("labmon", "labmon._core", "live"):
    sys.modules.pop(name, None)
sys.path.remove(str(root))
shutil.rmtree(root)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

EX_DIR = Path(tempfile.mkdtemp(prefix="pylearn_layout_ex_"))
atexit.register(shutil.rmtree, EX_DIR, ignore_errors=True)
sys.path.insert(0, str(EX_DIR))

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_origin(name: str) -> str:
    """
    Classify a module name WITHOUT importing it when possible:
      "builtin"  if it is in sys.builtin_module_names
      "stdlib"   if it is in sys.stdlib_module_names (but not builtin)
      "missing"  if importing it raises ModuleNotFoundError
      "other"    for anything else that imports fine (third-party / local)
    ex_origin("sys") -> "builtin", ex_origin("json") -> "stdlib".
    """
    todo()


def ex_load_entry_point(spec: str):
    """
    Resolve an entry-point style string "module.path:attribute" and return
    the attribute object. ex_load_entry_point("json:dumps") is json.dumps.
    Nested attributes are NOT required. Hint: str.partition, importlib,
    getattr.
    """
    todo()


def ex_fresh_value(mod_name: str, source: str) -> object:
    """
    Write `source` to EX_DIR/<mod_name>.py, then return the module's VALUE
    attribute AS DEFINED BY THIS SOURCE — even if a module with that name was
    imported earlier in this process with different content. Hint: import
    the first time, importlib.reload afterwards; invalidate_caches() after
    writing. ex_fresh_value("m", "VALUE = 1") -> 1; then
    ex_fresh_value("m", "VALUE = 2") -> 2.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("origin builtin", ex_origin, "builtin", "sys")
check("origin stdlib", ex_origin, "stdlib", "json")
check("origin missing", ex_origin, "missing", "no_such_module_pylearn")
check("origin local", ex_origin, "other", "toolkit")
check("entry_point json:dumps", ex_load_entry_point, lambda f: f is json.dumps, "json:dumps")
check("entry_point os.path:join", ex_load_entry_point,
      lambda f: f("a", "b") == "a/b", "os.path:join")
check("fresh_value first", ex_fresh_value, 1, "pylearn_fresh", "VALUE = 1")
check("fresh_value after change", ex_fresh_value, 2, "pylearn_fresh", "VALUE = 2")

summary()
