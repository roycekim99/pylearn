"""
venv, pip and pyproject.toml — without installing anything

A virtual environment is a private copy of the interpreter's search paths so
each project can have its own third-party packages. This lesson explains
what `python -m venv` creates, how `pip` fits, requirements.txt versus
pyproject.toml, and how to DETECT from inside Python whether you are in a
venv and what is installed. Nothing is installed or downloaded here; it only
inspects the interpreter you are running. You should know sys.path from
lesson 01. In real work, "it works on my machine" is almost always a venv
or dependency problem, and this is the vocabulary for fixing it.
"""

import os
import sys
import sysconfig
import tomllib                      # 3.11+: read-only TOML parser in the stdlib
from importlib import metadata

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Which Python am I, and where does it look?
# ===========================================================================
section("1. Which Python am I, and where does it look?")

demo("sys.executable")              # the binary running right now
demo("sys.version_info[:2]")
demo("sys.prefix")                  # root of THIS environment's libraries
demo("sys.base_prefix")             # root of the interpreter it was created from
# In a venv, prefix != base_prefix. Outside one they are equal. This is the
# official way to detect a venv from code.
in_venv = sys.prefix != sys.base_prefix
demo("in_venv")
demo("os.environ.get('VIRTUAL_ENV')")   # set by `activate`; usually None otherwise (pyenv shims may set it too)
# Where would `pip install` put packages for THIS interpreter?
demo("sysconfig.get_paths()['purelib'].rsplit('/', 3)[-3:]")
demo("'site-packages' in ' '.join(sys.path)")

# ===========================================================================
# 2. What `python -m venv` actually makes
# ===========================================================================
section("2. What `python -m venv` actually makes")

note("$ python3 -m venv .venv            # creates a folder, takes ~2 seconds",
     "",
     ".venv/",
     "  pyvenv.cfg                        # 'home = /path/to/base/python' + version",
     "  bin/python  (Scripts\\python.exe)  # symlink/copy of the base interpreter",
     "  bin/activate                      # shell script: puts bin/ first on PATH",
     "  bin/pip                           # pip wired to THIS environment",
     "  lib/python3.X/site-packages/      # where your installs go",
     "",
     "The interpreter finds pyvenv.cfg next to its binary, and that single",
     "file is what makes sys.prefix point at .venv instead of the system.")
note("Activate:   source .venv/bin/activate      (bash/zsh)",
     "            .venv\\Scripts\\activate        (Windows cmd)",
     "Deactivate: deactivate",
     "Activation is a convenience; `.venv/bin/python script.py` works without it.")

# ===========================================================================
# 3. pip — the installer
# ===========================================================================
section("3. pip — the installer")

note("$ python -m pip install requests          # into the ACTIVE environment",
     "$ python -m pip install 'rich>=13,<14'     # version specifiers",
     "$ python -m pip install -e .               # editable install of THIS project",
     "$ python -m pip list                       # what is here",
     "$ python -m pip freeze > requirements.txt  # pin exact versions",
     "$ python -m pip install -r requirements.txt",
     "",
     "Write `python -m pip`, not bare `pip`: it guarantees you use the pip",
     "that belongs to the python you think you are using.")

# Inspect installed distributions WITHOUT pip, through importlib.metadata.
dists = sorted({d.metadata["Name"] for d in metadata.distributions()}, key=str.lower)
demo("len(dists)")
demo("dists[:5]")
demo("metadata.version('pip')")     # raises PackageNotFoundError if pip is absent
demo("metadata.version('definitely-not-installed')")
note("A *distribution* (what you pip install, e.g. 'Pillow') and the import",
     "name ('PIL') can differ. importlib.metadata.packages_distributions()",
     "maps import names to distribution names.")

# ===========================================================================
# 4. requirements.txt vs pyproject.toml
# ===========================================================================
section("4. requirements.txt vs pyproject.toml")

note("requirements.txt  = a flat list of pins for REPRODUCING an environment.",
     "pyproject.toml    = the project's own metadata and dependency RANGES,",
     "                    plus tool config. One file replaces setup.py,",
     "                    setup.cfg, MANIFEST.in and most tool-specific files.")

PYPROJECT = """\
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "labmon"
version = "0.1.0"
description = "Tiny server room monitor"
requires-python = ">=3.12"
dependencies = ["rich>=13", "httpx>=0.27"]

[project.optional-dependencies]
dev = ["pytest>=8", "ruff"]

[project.scripts]
labmon = "labmon.cli:main"          # creates a `labmon` command on install

[tool.ruff]
line-length = 100
"""
print(PYPROJECT)
cfg = tomllib.loads(PYPROJECT)     # prove it is valid TOML
demo("cfg['project']['name']")
demo("cfg['project']['dependencies']")
demo("cfg['project']['scripts']")
demo("list(cfg)")
note("With this file:  pip install -e '.[dev]'  installs the project, its",
     "deps and the dev extras, and puts `labmon` on your PATH.")

# ===========================================================================
# 5. The newer tools, briefly
# ===========================================================================
section("5. The newer tools, briefly")

note("uv     : drop-in, very fast replacement for pip + venv (uv venv, uv pip",
     "         install, uv sync from pyproject). Written in Rust.",
     "pipx   : installs command-line TOOLS (ruff, black, httpie) each in its",
     "         own isolated venv so they never conflict with your projects.",
     "pip-tools / poetry / hatch / pdm : lock files and project management.",
     "",
     "Whatever you pick, the mechanics underneath are the ones in section 1:",
     "a prefix, a site-packages folder, and sys.path pointing at it.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_in_venv() -> bool:
    """
    Return True if the interpreter running this file is inside a virtual
    environment, False otherwise. Use the sys attributes from section 1,
    NOT the VIRTUAL_ENV variable (which is only set by `activate`).
    """
    todo()


def ex_parse_requirements(text: str) -> dict[str, str | None]:
    """
    Parse requirements.txt content. Each non-empty, non-comment line is
    NAME followed by an optional version specifier (==, >=, <=, ~=, >, <, !=).
    Return {name: specifier-or-None}. Ignore blank lines, lines starting
    with '#', and anything after an inline ' #'.
    ex_parse_requirements("rich>=13\\nnumpy\\n# dev\\npytest==8.1  # tests\\n")
      -> {"rich": ">=13", "numpy": None, "pytest": "==8.1"}
    Hint: re.match(r"([A-Za-z0-9_.-]+)\\s*(.*)", line)
    """
    todo()


def ex_project_name(pyproject_text: str) -> str | None:
    """
    Return the [project] name from pyproject.toml text, or None if there is
    no [project] table or no name. ex_project_name(PYPROJECT) -> "labmon".
    Hint: tomllib.loads and dict.get.
    """
    todo()


def ex_installed_lower() -> set[str]:
    """
    Return the set of installed distribution names, lower-cased, using
    importlib.metadata.distributions(). Must contain 'pip' on a normal
    install. Hint: d.metadata["Name"] for each distribution.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("in_venv matches sys", ex_in_venv, sys.prefix != sys.base_prefix)
check("parse_requirements", ex_parse_requirements,
      {"rich": ">=13", "numpy": None, "pytest": "==8.1"},
      "rich>=13\nnumpy\n# dev\npytest==8.1  # tests\n")
check("parse_requirements empty", ex_parse_requirements, {}, "\n# nothing here\n")
check("project_name", ex_project_name, "labmon", PYPROJECT)
check("project_name missing table", ex_project_name, None, "[tool.ruff]\nline-length = 88\n")
check("installed_lower", ex_installed_lower,
      lambda got: isinstance(got, set) and got == {n.lower() for n in dists})

summary()
