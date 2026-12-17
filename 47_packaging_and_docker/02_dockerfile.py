"""
Dockerfile: the recipe for an image

Each line of a Dockerfile adds a layer, and Docker reuses a layer until
something it depends on changes. You should have done lesson 1. The order of
the lines decides whether a rebuild takes seconds or minutes.
"""

import shutil

from toolkit import section, note, demo, todo, check, summary, exercises_block, skip

DOCKERFILE = """
FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml ./
RUN pip install --no-cache-dir "fastapi" "uvicorn"
COPY . .
USER 1000
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""

# ===========================================================================
# 1. Line by line
# ===========================================================================
section("1. Line by line")

# FROM: the image to start from. slim is a small Debian with Python.
# WORKDIR: the folder later lines run in. COPY: files from your project.
# RUN: a command at build time. CMD: what starts when the container runs.
for line in DOCKERFILE.strip().splitlines():
    print("  " + line)

# ===========================================================================
# 2. Layer order
# ===========================================================================
section("2. Layer order")

# Dependencies are installed BEFORE the source is copied. Editing your code
# then leaves the slow install layer cached.
note("A .dockerignore file keeps .env, .git and .venv out of the image.",
     "0.0.0.0 means 'listen on every interface'. 127.0.0.1 would be unreachable",
     "from outside the container.")

# ===========================================================================
# 3. Trying it
# ===========================================================================
section("3. Trying it")

if shutil.which("docker"):
    note("Docker is installed. In a folder with that Dockerfile and a main.py:",
         "docker build -t ticket-bot .",
         "docker run --rm -p 8000:8000 --env-file .env ticket-bot")
else:
    skip("docker build", "docker is not installed, so just read the recipe")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_instructions(dockerfile: str) -> list:
    """The first word of every line that is not blank and not a # comment."""
    todo()


def ex_runs_as_root(dockerfile: str) -> bool:
    """True when there is no USER line, or the last one is root or 0."""
    todo()


def ex_cache_friendly(dockerfile: str) -> bool:
    """True when the first "RUN pip" line comes before the "COPY . ." line."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

BAD = "FROM python:3.12\n# demo\nCOPY . .\n\nRUN pip install fastapi\n"

check("instructions", ex_instructions, ["FROM", "COPY", "RUN"], BAD)
check("root", lambda: (ex_runs_as_root(BAD), ex_runs_as_root(DOCKERFILE)), (True, False))
check("root after switch back", ex_runs_as_root, True, "USER app\nUSER root\n")
check("cache", lambda: (ex_cache_friendly(DOCKERFILE), ex_cache_friendly(BAD)), (True, False))
summary()
