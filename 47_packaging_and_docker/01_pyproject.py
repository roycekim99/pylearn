"""
pyproject.toml: the file that makes code installable

pyproject.toml names the project, its dependencies and the commands it adds.
You should have done 08_modules_and_packages/04_venv_pip_and_pyproject.py.
With it, `pip install .` works on any machine.
"""

import tomllib

from toolkit import section, note, demo, todo, check, summary, exercises_block

PYPROJECT = """
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "ticket-bot"
version = "0.3.0"
requires-python = ">=3.12"
dependencies = ["fastapi>=0.100", "httpx==0.28.1"]

[project.optional-dependencies]
dev = ["pytest"]

[project.scripts]
ticket-bot = "ticket_bot.cli:main"
"""

# ===========================================================================
# 1. It is just data
# ===========================================================================
section("1. It is just data")

data = tomllib.loads(PYPROJECT)           # 3.11+
demo("data['project']['name']")
demo("data['project']['dependencies']")
demo("data['build-system']['build-backend']")

# ===========================================================================
# 2. Commands it installs
# ===========================================================================
section("2. Commands it installs")

# "package.module:function": after install, typing ticket-bot calls main().
demo("data['project']['scripts']['ticket-bot'].partition(':')")

# ===========================================================================
# 3. Pinning
# ===========================================================================
section("3. Pinning")

note(">= accepts newer releases. == is one exact release.",
     "A library uses ranges. A service you ship also commits a lock file (uv.lock),",
     "so the image built next month gets the same versions as the one tested today.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_unpinned(toml_text: str) -> list:
    """The dependencies in [project] that do not use ==, in order."""
    todo()


def ex_entry_point(toml_text: str, command: str) -> tuple:
    """Return (module, function) for a command in [project.scripts]."""
    todo()


def ex_bump_patch(version: str) -> str:
    """ex_bump_patch("0.3.9") -> "0.3.10" """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("unpinned", ex_unpinned, ["fastapi>=0.100"], PYPROJECT)
check("entry_point", ex_entry_point, ("ticket_bot.cli", "main"), PYPROJECT, "ticket-bot")
check("bump_patch", ex_bump_patch, "0.3.10", "0.3.9")
summary()
