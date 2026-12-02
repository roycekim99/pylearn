"""
Packages: folders of modules, __init__.py, relative imports

A package is a directory the import system treats as a module containing
other modules. This lesson builds a real package inside a temp folder, then
pokes at it: `__init__.py`, dotted and relative imports, `__all__`,
submodules that are NOT loaded automatically, and namespace packages. You
should know lesson 01 (sys.path, sys.modules). Every project bigger than one
file is a package, and most "attempted relative import" errors come from
not understanding what is shown here.
"""

import atexit
import importlib
import shutil
import sys
import tempfile
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Build a package on disk
# ===========================================================================
section("1. Build a package on disk")

# Layout we are about to write (a tiny homelab toolkit):
#
#     homelab/                 <- package  (folder + __init__.py)
#         __init__.py          <- runs when you `import homelab`
#         hosts.py             <- module    homelab.hosts
#         net/                 <- subpackage homelab.net
#             __init__.py
#             scan.py          <- module    homelab.net.scan
#
root = Path(tempfile.mkdtemp(prefix="pylearn_pkg_"))
(root / "homelab" / "net").mkdir(parents=True)


def write(rel: str, text: str) -> None:
    (root / rel).write_text(text)


write("homelab/__init__.py", '''\
"""homelab — toy package for the packages lesson."""
print("    [homelab/__init__.py running]")
__version__ = "0.1"

# Re-export: lift a name from a submodule to the package top level so users
# can write `homelab.Host` instead of `homelab.hosts.Host`.
from .hosts import Host, ping          # relative import: "from THIS package's hosts"

# __all__ controls `from homelab import *` AND documents the public API.
__all__ = ["Host", "ping", "__version__"]
''')

write("homelab/hosts.py", '''\
print("    [homelab/hosts.py running]")
class Host:
    def __init__(self, name, ip):
        self.name, self.ip = name, ip
    def __repr__(self):
        return f"Host({self.name!r}, {self.ip!r})"
def ping(host):
    return f"pong from {host.name}"
def _internal():                       # underscore: private by convention
    return "not for export"
''')

write("homelab/net/__init__.py", "")  # empty is fine; it just marks the folder
write("homelab/net/scan.py", '''\
from ..hosts import Host               # two dots: go UP one package, then .hosts
from . import __name__ as pkg_name     # one dot: this package (homelab.net)
def scan(subnet):
    return [Host(f"node{i}", f"{subnet}.{i}") for i in range(1, 3)]
''')

# Make `root` importable. Anything directly under a sys.path entry is a
# top-level name: `homelab` is, `hosts` is NOT (it is nested).
sys.path.insert(0, str(root))
importlib.invalidate_caches()           # files created after startup -> refresh the finder's cache

# ===========================================================================
# 2. Importing the package
# ===========================================================================
section("2. Importing the package")

import homelab                          # runs __init__.py, which imports .hosts
demo("homelab.__version__")
demo("homelab.Host('nas', '10.47.1.5')")  # re-exported name works
demo("homelab.hosts.ping(homelab.Host('nas', '10.47.1.5'))")
demo("homelab.__path__")                # packages have __path__: where to look for submodules
demo("'homelab.hosts' in sys.modules")  # submodules are cached by DOTTED name

# Submodules are NOT loaded for free: __init__.py never imported .net
demo("homelab.net")
import homelab.net.scan                 # this imports homelab (cached), homelab.net, homelab.net.scan
demo("homelab.net.scan.scan('10.47.1')")
demo("homelab.net.scan.pkg_name")
note("`import a.b.c` binds only `a`; a.b and a.b.c become attributes.")

# ===========================================================================
# 3. __all__ and star imports
# ===========================================================================
section("3. __all__ and star imports")

# Star-import into a scratch namespace so we can see what it binds
# without polluting this lesson:
ns = {}; exec("from homelab import *", ns)
demo("sorted(k for k in ns if not k.startswith('__b'))")
# Without __all__, star-import binds every non-underscore name, including
# modules you merely imported — a common source of accidental exports.
ns2 = {}; exec("from homelab.hosts import *", ns2)
demo("sorted(k for k in ns2 if not k.startswith('__'))")  # _internal is excluded

# ===========================================================================
# 4. Relative imports only work INSIDE a package
# ===========================================================================
section("4. Relative imports only work INSIDE a package")

# A relative import needs __package__ to resolve "."; a top-level module
# (or a script) has no parent, so it fails:
write("lonely.py", "from . import something\n")
importlib.invalidate_caches()
demo("importlib.import_module('lonely')")
sys.modules.pop("lonely", None)
note("This is also why `python homelab/net/scan.py` fails but",
     "`python -m homelab.net.scan` works: -m sets __package__ correctly.")

# importlib.import_module understands relative names if you tell it the package:
demo("importlib.import_module('.hosts', 'homelab').__name__")

# ===========================================================================
# 5. Namespace packages (no __init__.py)
# ===========================================================================
section("5. Namespace packages (no __init__.py)")

# PEP 420: a folder WITHOUT __init__.py is still importable. The twist: one
# name may be spread over several sys.path entries; Python merges them into
# a single package whose __path__ lists every location. Plugin systems use it.
root_a, root_b = root / "plugins_a", root / "plugins_b"
(root_a / "tools").mkdir(parents=True); (root_b / "tools").mkdir(parents=True)
(root_a / "tools" / "alpha.py").write_text("NAME = 'alpha (from plugins_a)'\n")
(root_b / "tools" / "beta.py").write_text("NAME = 'beta (from plugins_b)'\n")
sys.path[:0] = [str(root_a), str(root_b)]
importlib.invalidate_caches()

import tools.alpha, tools.beta          # noqa: E401  one package, two directories
demo("tools.alpha.NAME, tools.beta.NAME")
demo("len(list(tools.__path__))")       # 2 portions merged; also: no __file__
note("Prefer a regular package (with __init__.py) for your own code.")

# Clean up everything so the exercises start from a neutral state.
for name in [n for n in sys.modules if n.split(".")[0] in ("homelab", "tools")]:
    del sys.modules[name]
sys.path[:] = [p for p in sys.path if not p.startswith(str(root))]
shutil.rmtree(root)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# Scratch directory for the exercises; atexit removes it AFTER summary().
EX_DIR = Path(tempfile.mkdtemp(prefix="pylearn_pkg_ex_"))
atexit.register(shutil.rmtree, EX_DIR, ignore_errors=True)
sys.path.insert(0, str(EX_DIR))

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_package(parent: str, name: str, modules: dict[str, str]) -> str:
    """
    Create a regular package called `name` inside directory `parent`:
    a folder with an EMPTY __init__.py plus one <key>.py file per entry in
    `modules` whose content is the value. Return the path of the __init__.py
    as a string. Call importlib.invalidate_caches() at the end so the new
    package is importable immediately.
    ex_make_package("/tmp/x", "lab", {"core": "X = 1"}) -> "/tmp/x/lab/__init__.py"
    """
    todo()


def ex_import_relative(name: str, package: str):
    """
    Import a RELATIVE module name (".decoder", "..", ".x.y") resolved
    against `package`, and return the module object.
    ex_import_relative(".decoder", "json").__name__ -> "json.decoder"
    Hint: importlib.import_module takes a second argument.
    """
    todo()


def ex_is_package(module) -> bool:
    """
    Return True if `module` is a package (regular or namespace), False for a
    plain module. ex_is_package(json) -> True, ex_is_package(math) -> False.
    Hint: which attribute did section 2 show that only packages have?
    """
    todo()


def ex_public_api(module) -> list[str]:
    """
    Return the module's public API: list(__all__) if it has one, otherwise
    the sorted non-underscore attribute names. If __all__ names something
    the module does NOT define, raise ValueError (a real bug worth catching).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

import json, math, types  # noqa: E401

def _raises(exc_type, fn, *args) -> bool:   # True if fn(*args) raises exc_type
    try:
        fn(*args)
    except exc_type:
        return True
    return False


check("make_package returns init path", ex_make_package,
      str(EX_DIR / "lab" / "__init__.py"), str(EX_DIR), "lab", {"core": "X = 1"})
check("make_package is importable + empty init", ex_make_package,
      lambda init: Path(init).read_text() == ""
      and importlib.import_module("lab2.util").f() == "f",
      str(EX_DIR), "lab2", {"util": "def f():\n    return 'f'"})
check("import_relative sibling", ex_import_relative,
      lambda mod: mod.__name__ == "json.decoder", ".decoder", "json")
check("import_relative parent", ex_import_relative,
      lambda mod: mod is json, "..", "json.decoder")
check("is_package regular", ex_is_package, True, json)
check("is_package plain", ex_is_package, False, math)
check("public_api with __all__", ex_public_api, list(json.__all__), json)
fake = types.ModuleType("fake"); fake.b, fake.a, fake._c = 1, 2, 3
check("public_api without __all__", ex_public_api, ["a", "b"], fake)
broken = types.ModuleType("broken"); broken.__all__ = ["ghost"]
check("public_api detects bad __all__", _raises, True, ValueError, ex_public_api, broken)

summary()
