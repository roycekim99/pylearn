"""
Monkeypatching, reload, sys.modules and import hooks

Modules are mutable objects and the import system is written in Python, so
you can swap functions at runtime, reload edited files, plant fake modules,
and even serve a module from a string. You should know chapter 08 (modules)
and chapter 15 (mocking). Why it matters: this is how pytest's
monkeypatch fixture, hot-reload dev servers, coverage tools and plugin
systems work; and knowing it tells you where to look when "the wrong
version of X got imported".
"""

import importlib
import importlib.abc
import importlib.metadata
import importlib.util
import sys
import tempfile
import time
import types
from pathlib import Path
from unittest import mock

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Monkeypatching: swap an attribute, then PUT IT BACK
# ===========================================================================
section("1. Monkeypatching: swap an attribute, then PUT IT BACK")

# A module attribute is just a name in a dict. Reassign it and every caller
# that does `time.time()` sees your version. Callers who did
# `from time import time` earlier keep the original (they hold the object).
def frozen_clock():
    return 1_700_000_000.0

original = time.time
time.time = frozen_clock
try:
    demo("time.time()")
finally:
    time.time = original                     # always restore, even on error
demo("time.time() > 1_700_000_000.0")

# unittest.mock.patch does the save/replace/restore for you (chapter 15 recap).
with mock.patch("time.time", return_value=42.0):
    demo("time.time()")
demo("time.time() == 42.0")
with mock.patch.object(Path, "home", return_value=Path("/srv/fake")):
    demo("Path.home()")
note("Patch where the name is LOOKED UP, not where it is defined: if",
     "mymod does `from time import time`, patch 'mymod.time'.")

# ===========================================================================
# 2. importlib.reload: pick up edits to a module file
# ===========================================================================
section("2. importlib.reload: pick up edits to a module file")

tmp = tempfile.TemporaryDirectory()
root = Path(tmp.name)
sys.path.insert(0, str(root))                # make the temp folder importable
(root / "hot.py").write_text("VERSION = 1\ndef greet(): return 'v1'\n")
import hot                                   # noqa: E402  (deliberately late)
demo("hot.VERSION, hot.greet()")
# Gotcha: the import system trusts a cached .pyc if the source's mtime AND
# size are unchanged. Two edits within one second with the same byte count
# would be ignored, so this second version is deliberately longer.
(root / "hot.py").write_text("VERSION = 2\ndef greet(): return 'v2 (reloaded)'\n")
import hot                                   # noqa: E402
demo("hot.VERSION")                          # cached: import does nothing the 2nd time
hot = importlib.reload(hot)                  # re-executes the file into the SAME module object
demo("hot.VERSION, hot.greet()")
note("reload re-runs the module body in the existing namespace: old names",
     "that were removed from the file survive, and classes already",
     "instantiated keep pointing at the OLD class object. Prefer restarting.")

# ===========================================================================
# 3. sys.modules: the import cache you can edit
# ===========================================================================
section("3. sys.modules: the import cache you can edit")

demo("'hot' in sys.modules")
demo("sys.modules['hot'] is hot")
# Plant a fake module: anything importing it gets your object. Test suites
# use this to stub out heavy or unavailable dependencies.
fake = types.ModuleType("gpu_driver")
fake.available = lambda: False
sys.modules["gpu_driver"] = fake
import gpu_driver                            # noqa: E402
demo("gpu_driver.available()")
del sys.modules["gpu_driver"]                # un-plant it
demo("importlib.util.find_spec('gpu_driver')")   # None -> genuinely not importable
# Deleting an entry forces a fresh import next time (the other way to 'reload').
del sys.modules["hot"]
import hot                                   # noqa: E402
demo("hot.VERSION")

# ===========================================================================
# 4. __import__ and importlib.import_module
# ===========================================================================
section("4. __import__ and importlib.import_module")

demo("__import__('json').dumps([1])")        # what the import statement calls
demo("importlib.import_module('os.path').basename('/a/b.txt')")
demo("__import__('os.path').__name__")       # gotcha: returns the TOP package
note("Use importlib.import_module('pkg.mod') for dynamic imports; __import__",
     "is low-level and returns the top-level package for dotted names.")

# ===========================================================================
# 5. A meta_path finder that serves modules from strings
# ===========================================================================
section("5. A meta_path finder that serves modules from strings")

SOURCES = {
    "virtual_cfg": "HOST = 'storage-01'\nPORT = 2049\ndef url(): return f'nfs://{HOST}:{PORT}'\n",
}


class StringFinder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    """Finder: do I know this name?  Loader: fill in the module object."""

    def find_spec(self, fullname, path, target=None):
        if fullname in SOURCES:
            return importlib.util.spec_from_loader(fullname, self, origin="<string>")
        return None                          # not mine -> next finder on sys.meta_path

    def create_module(self, spec):
        return None                          # default: a plain ModuleType

    def exec_module(self, module):
        exec(SOURCES[module.__name__], module.__dict__)


finder = StringFinder()
sys.meta_path.insert(0, finder)              # first in line
try:
    import virtual_cfg                       # noqa: E402
    demo("virtual_cfg.url()")
    demo("virtual_cfg.__spec__.origin")
    demo("[type(f).__name__ for f in sys.meta_path][:3]")
finally:
    sys.meta_path.remove(finder)
    sys.modules.pop("virtual_cfg", None)
note("sys.meta_path is a list of finders consulted in order. The standard",
     "ones handle builtins, frozen modules, and sys.path. Yours can serve",
     "code from a database, a zip, a URL, or encrypted bytes.")

# ===========================================================================
# 6. Why plugins use entry points instead of this
# ===========================================================================
section("6. Why plugins use entry points instead of this")

note("Import hooks are for the import SYSTEM. For 'load whatever plugins are",
     "installed', packages declare entry points in pyproject.toml:",
     "  [project.entry-points.'myapp.plugins']",
     "  backup = 'myapp_backup:Plugin'",
     "and the host app does importlib.metadata.entry_points(group=...).",
     "Each value is 'module:attr', which lesson exercise 1 below parses.")
demo("len(list(importlib.metadata.entry_points(group='console_scripts'))) >= 0")

# ---- cleanup of everything this lesson created -----------------------------
sys.path.remove(str(root))
sys.modules.pop("hot", None)
tmp.cleanup()
demo("root.exists()")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_import_attr(ref: str):
    """
    Resolve an entry-point style reference 'module.path:attr' and return the
    attribute object. ex_import_attr('math:sqrt') is math.sqrt;
    ex_import_attr('os.path:join') is os.path.join. Use importlib.import_module
    and getattr; a missing attribute should raise AttributeError.
    """
    todo()


def ex_module_from_source(name: str, src: str) -> types.ModuleType:
    """
    Build a module object named `name` by executing `src` in its namespace,
    WITHOUT touching sys.modules or the filesystem. m =
    ex_module_from_source('m', 'X = 1\\ndef f(): return X + 1'); m.f() -> 2;
    'm' not in sys.modules. Hint: types.ModuleType and exec(src, m.__dict__).
    """
    todo()


def ex_patched_call(target, name: str, replacement, fn):
    """
    Temporarily set attribute `name` on `target` to `replacement`, call fn()
    with no arguments, restore the ORIGINAL attribute (even if fn raises)
    and return fn's result. ex_patched_call(time, 'time', lambda: 1.0,
    lambda: time.time()) -> 1.0 and time.time is back to normal afterwards.
    (Note the lambda: passing `time.time` itself would capture the ORIGINAL
    function before you patch it. Section 1 explained why.)
    Do not use unittest.mock; use try/finally.
    """
    todo()


def ex_string_importer(sources: dict) -> object:
    """
    Install and RETURN a meta_path finder/loader that serves each
    sources[name] (a string of Python source) as module `name`. After
    f = ex_string_importer({'zz_virtual': 'ANSWER = 42'}),
    `import zz_virtual` works and zz_virtual.ANSWER == 42. Names not in
    `sources` must fall through to the normal finders (return None). The
    check removes the finder from sys.meta_path afterwards.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _patched_checks():
    sentinel = time.time
    got = ex_patched_call(time, "time", lambda: 1.0, lambda: time.time())
    try:
        ex_patched_call(time, "time", lambda: 2.0, lambda: 1 / 0)
    except ZeroDivisionError:
        pass
    return got, time.time is sentinel


def _importer_checks():
    f = ex_string_importer({"zz_virtual": "ANSWER = 42"})
    try:
        mod = importlib.import_module("zz_virtual")
        still_normal = importlib.import_module("json").__name__
        return mod.ANSWER, still_normal
    finally:
        if f in sys.meta_path:
            sys.meta_path.remove(f)
        sys.modules.pop("zz_virtual", None)


check("import_attr", ex_import_attr, lambda r: r(16) == 4.0, "math:sqrt")
check("import_attr: nested", ex_import_attr, lambda r: r("a", "b") == "a/b", "os.path:join")
check("module_from_source", lambda: ex_module_from_source("m", "X = 1\ndef f(): return X + 1").f(), 2)
check("module_from_source: not cached", lambda: ex_module_from_source("zz_m", "pass") and "zz_m" in sys.modules, False)
check("patched_call restores", _patched_checks, (1.0, True))
check("string_importer", _importer_checks, (42, "json"))

summary()
