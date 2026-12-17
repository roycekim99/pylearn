"""
settings and health: behaving well inside a container

The same image runs in testing and in production, so everything that differs
comes from environment variables. You should have done Chapter 39 lesson 3. A
health check lets whatever runs the container restart it when it is broken.
"""

import os
from dataclasses import dataclass

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Read settings once, at startup
# ===========================================================================
section("1. Read settings once, at startup")


@dataclass(frozen=True)
class Settings:
    database_url: str
    port: int = 8000
    debug: bool = False

    @classmethod
    def from_env(cls, env: dict) -> "Settings":
        return cls(database_url=env["DATABASE_URL"],          # required: fail loudly
                   port=int(env.get("PORT", "8000")),
                   debug=env.get("DEBUG", "").lower() in ("1", "true", "yes"))


demo("Settings.from_env({'DATABASE_URL': 'sqlite://', 'PORT': '9000'})")
demo("Settings.from_env({})")               # better to fail now than on request 1
demo("bool('false')")                       # why DEBUG is compared, not bool()-ed
demo("os.environ.get('PORT')")

# ===========================================================================
# 2. Health
# ===========================================================================
section("2. Health")


def health(checks: dict) -> tuple:
    results = {}
    for name, probe in checks.items():
        try:
            probe()
            results[name] = "ok"
        except OSError as error:
            results[name] = str(error)
    status = 200 if all(v == "ok" for v in results.values()) else 503
    return status, results


def down():
    raise OSError("connection refused")


demo("health({'database': lambda: None})")
demo("health({'database': lambda: None, 'cache': down})")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_missing_settings(env: dict, required: list) -> list:
    """The required names that are absent or empty, in order."""
    todo()


def ex_parse_env_file(text: str) -> dict:
    """
    Read KEY=VALUE lines. Skip blank lines and lines starting with #. Split at
    the first = only.
    """
    todo()


def ex_safe_url(url: str) -> str:
    """
    Hide the password before logging a URL:
    "postgresql://app:s3cret@db:5432/x" -> "postgresql://app:***@db:5432/x"
    A URL with no password is returned unchanged.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("missing_settings", ex_missing_settings, ["B", "C"], {"A": "1", "B": ""}, ["A", "B", "C"])
check("parse_env_file", ex_parse_env_file, {"A": "1", "URL": "x?y=2"},
      "# c\nA=1\n\nURL=x?y=2\n")
check("safe_url", ex_safe_url, "postgresql://app:***@db:5432/x",
      "postgresql://app:s3cret@db:5432/x")
check("safe_url plain", ex_safe_url, "http://db:5432/x", "http://db:5432/x")
summary()
