"""
Imports: find it, run it once, cache it

`import` looks like a declaration but it is a statement that *executes*. This
lesson shows the four import forms, what Python does behind `import x`
(search sys.path, run the file top to bottom exactly once, store the result
in sys.modules), and why that one-time execution explains both "my module's
print only showed once" and the dreaded circular import. You should know
functions and exceptions. In real code, understanding the cache is what lets
you reason about startup cost, globals shared between files, and import loops.
"""

import importlib
import shutil
import sys
import tempfile
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The four forms of import
# ===========================================================================
section("1. The four forms of import")

# Form 1: bind the module object to its own name. Access members with a dot.
import math
demo("math.sqrt(16)")

# Form 2: alias. The module is the same object, you just chose a shorter name.
import math as m
demo("m is math")

# Form 3: pull specific names into THIS namespace. `sqrt` is now a global here.
from math import sqrt, pi
demo("sqrt(2) * pi")

# Form 4: star import. Dumps every public name into your namespace. Avoid it
# outside the REPL: you can no longer tell where a name came from, and a later
# `from other import *` can silently shadow the first.
from math import *          # noqa: F403  (linters complain, with reason)
demo("floor(2.7)")          # where did `floor` come from? you have to guess

note("Idiom: `import x` for modules you use a lot, `from x import y` for",
     "one or two specific names. Never `import *` in a file you'll keep.")

# ===========================================================================
# 2. A module object is just a namespace
# ===========================================================================
section("2. A module object is just a namespace")

demo("type(math)")
demo("math.__name__")
demo("__name__")                    # this file, run as a script, is '__main__'
demo("[n for n in dir(math) if n.startswith('is')]")
# Modules are mutable objects. You CAN assign into them (don't, usually):
math.answer = 42
demo("m.answer")                    # same object -> the alias sees it

# ===========================================================================
# 3. What `import` actually does
# ===========================================================================
section("3. What `import` actually does")

# Step 1 FIND: walk sys.path looking for  name.py, name/__init__.py, or a
#        compiled extension. sys.path[0] is the directory of the script you
#        ran; PYTHONPATH entries and site-packages come after.
demo("sys.path[0]")
demo("len(sys.path)")
# Step 2 EXECUTE: run the file top to bottom in a fresh namespace. Every
#        def/class/assignment at top level becomes an attribute of the module.
# Step 3 CACHE: store the module in sys.modules under its name. Any later
#        import of that name just returns the cached object. No re-run.
demo("'math' in sys.modules")
demo("sys.modules['math'] is math")

# Because import is a plain statement that does FIND/EXECUTE/CACHE/BIND when
# reached, it is legal anywhere a statement is: mid-file, inside a function,
# inside an if. The cache makes repeated imports nearly free. PEP 8 still says
# "top of the file" so dependencies are visible at a glance; the exceptions
# that real code uses are (1) breaking a circular import (section 5), (2)
# deferring a slow import until it is needed, (3) optional dependencies.
def fmt_json(obj):
    import json                         # only paid for by callers of fmt_json
    return json.dumps(obj)
demo("fmt_json({'ok': True})")
demo("'json' in sys.modules")           # and now it is cached for everyone

# Proof that the body runs ONCE. Build a module in a temp dir that announces
# itself when executed, then import it twice.
tmp = Path(tempfile.mkdtemp(prefix="pylearn_imports_"))
(tmp / "noisy.py").write_text(
    'print("    [noisy.py body is running]")\n'
    "calls = 0\n"
    "def hello():\n"
    "    return 'hi from noisy'\n"
)
sys.path.insert(0, str(tmp))        # make the temp dir findable (step 1)
importlib.invalidate_caches()       # we created files after startup; tell the finder
sys.dont_write_bytecode = True      # no __pycache__ for temp modules (lesson 05 says why)

import noisy                        # <- body runs, you see the print
import noisy as again               # <- cached, nothing printed
demo("again is noisy")
demo("noisy.hello()")
note("Side effects in a module body happen once per process. That is why",
     "config loading at module top level is common — and why it bites in tests.")

# Mutating module state is shared by everyone who imported it:
noisy.calls += 1
demo("sys.modules['noisy'].calls")

# ===========================================================================
# 4. Forcing a re-run: importlib.reload
# ===========================================================================
section("4. Forcing a re-run: importlib.reload")

# Change the file on disk, import again: nothing happens (cached).
(tmp / "noisy.py").write_text("def hello():\n    return 'hi from noisy v2'\n")
import noisy                        # no print, no change
demo("noisy.hello()")
# reload() re-executes the file INTO THE SAME module object.
importlib.reload(noisy)
demo("noisy.hello()")
demo("hasattr(noisy, 'calls')")     # old attributes survive a reload! (gotcha)

# ===========================================================================
# 5. Circular imports
# ===========================================================================
section("5. Circular imports")

# alpha imports beta, beta imports alpha. Python starts alpha, hits
# `import beta`, starts beta, which hits `from alpha import A`. alpha is
# *partially initialised* (it is in sys.modules but A is not defined yet), so
# the from-import fails.
(tmp / "alpha.py").write_text(
    "import beta\n"
    "A = 'defined in alpha'\n"
    "def use_b():\n"
    "    return beta.B\n"
)
(tmp / "beta.py").write_text(
    "from alpha import A      # alpha is not finished yet -> ImportError\n"
    "B = 'defined in beta'\n"
)
importlib.invalidate_caches()
demo("importlib.import_module('alpha')")
# A failed import leaves nothing useful behind; clean the partial entries.
for name in ("alpha", "beta"):
    sys.modules.pop(name, None)

# Fix 1: `import beta` (module reference) and look up beta.B when CALLED, not
#        at import time. Fix 2: move the import inside the function that needs
#        it. Fix 3 (best): split the shared thing into a third module.
(tmp / "beta.py").write_text(
    "import alpha             # fine: binds the partial module, no attribute lookup yet\n"
    "B = 'defined in beta'\n"
    "def use_a():\n"
    "    return alpha.A       # looked up at call time, alpha is complete by then\n"
)
importlib.invalidate_caches()
alpha = importlib.import_module("alpha")
demo("alpha.use_b()")
demo("sys.modules['beta'].use_a()")
note("Rule of thumb: a circular import is a design smell. Two modules that",
     "need each other usually want to be one module, or share a third.")

# Clean up: remove our temp modules so nothing leaks into the exercises.
for name in ("noisy", "alpha", "beta"):
    sys.modules.pop(name, None)
sys.path.remove(str(tmp))
shutil.rmtree(tmp)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_import_by_name(name: str):
    """
    Return the module object for the dotted module name given as a STRING.
    ex_import_by_name("json") is json  -> True.
    Hint: you cannot write `import name`; look at importlib.import_module.
    """
    todo()


def ex_is_loaded(name: str) -> bool:
    """
    Return True if the module called `name` has ALREADY been imported in this
    process (without importing it yourself). ex_is_loaded("sys") -> True,
    ex_is_loaded("no_such_module_xyz") -> False.
    """
    todo()


def ex_module_filename(name: str) -> str | None:
    """
    Import the module and return just the file name (not the full path) of
    the file it was loaded from, e.g. ex_module_filename("json") -> "__init__.py"
    and ex_module_filename("tempfile") -> "tempfile.py".
    Built-in modules such as "sys" have no file: return None for those.
    Hint: module.__file__ and pathlib.Path(...).name, plus getattr with a default.
    """
    todo()


def ex_star_names(module) -> list[str]:
    """
    Return, sorted, the names that `from module import *` would bind:
    if the module defines __all__, exactly those names; otherwise every
    attribute name that does not start with an underscore.
    ex_star_names(json) -> ['JSONDecodeError', 'JSONDecoder', ..., 'loads']
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

import json
import os
import types

check("import_by_name json", ex_import_by_name, lambda mod: mod is json, "json")
check("import_by_name dotted", ex_import_by_name, lambda mod: mod is os.path, "os.path")
check("is_loaded sys", ex_is_loaded, True, "sys")
check("is_loaded missing", ex_is_loaded, False, "no_such_module_xyz")
check("module_filename package", ex_module_filename, "__init__.py", "json")
check("module_filename plain", ex_module_filename, "tempfile.py", "tempfile")
check("module_filename builtin", ex_module_filename, None, "sys")
check("star_names with __all__", ex_star_names, sorted(json.__all__), json)
fake = types.ModuleType("fake")
fake.public, fake._private, fake.other = 1, 2, 3
check("star_names without __all__", ex_star_names, ["other", "public"], fake)

summary()
