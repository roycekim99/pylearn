"""
queries: tables, WHERE, JOIN and GROUP BY

A table is a list of rows with named columns, and SQL is how you ask it
questions. You should know lists and dicts (Chapter 03). Most "why is this
number wrong" work at a customer is a query like the ones here.
"""

import sqlite3

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Make tables and fill them
# ===========================================================================
section("1. Make tables and fill them")

SCHEMA = """
CREATE TABLE teams (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE calls (
    id INTEGER PRIMARY KEY,
    team_id INTEGER NOT NULL REFERENCES teams(id),
    model TEXT NOT NULL,
    tokens INTEGER NOT NULL
);
INSERT INTO teams VALUES (1, 'red'), (2, 'blue'), (3, 'green');
INSERT INTO calls (team_id, model, tokens) VALUES
    (1, 'small', 120), (1, 'large', 900), (2, 'small', 80), (1, 'small', 60);
"""


def new_db() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")     # a whole database in memory
    db.executescript(SCHEMA)
    return db


db = new_db()


def rows(sql: str) -> list:
    return db.execute(sql).fetchall()


demo("rows('SELECT name FROM teams ORDER BY name')")

# ===========================================================================
# 2. Filter and sort
# ===========================================================================
section("2. Filter and sort")

demo("rows('SELECT model, tokens FROM calls WHERE tokens > 100 ORDER BY tokens DESC')")
demo("rows('SELECT COUNT(*), SUM(tokens) FROM calls')")

# ===========================================================================
# 3. JOIN and GROUP BY
# ===========================================================================
section("3. JOIN and GROUP BY")

# JOIN puts each call next to its team. GROUP BY makes one row per team.
demo("""rows('''SELECT t.name, SUM(c.tokens) FROM teams t
         JOIN calls c ON c.team_id = t.id GROUP BY t.name''')""")
# 'green' is missing: an inner JOIN drops rows with no match. LEFT JOIN keeps them.
demo("""rows('''SELECT t.name, COALESCE(SUM(c.tokens), 0) FROM teams t
         LEFT JOIN calls c ON c.team_id = t.id GROUP BY t.name''')""")
note("NULL means 'no value'. Test for it with IS NULL, never with = NULL.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a SQL string; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_small_calls() -> str:
    """tokens of every 'small' model call, lowest first."""
    todo()


def ex_calls_per_model() -> str:
    """(model, number of calls), ordered by model."""
    todo()


def ex_top_team() -> str:
    """(name, total tokens) of the one team that used the most."""
    todo()


def ex_idle_teams() -> str:
    """names of teams that have made no calls."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def result(make_sql):
    return new_db().execute(make_sql()).fetchall()


check("small_calls", result, [(60,), (80,), (120,)], ex_small_calls)
check("calls_per_model", result, [("large", 1), ("small", 3)], ex_calls_per_model)
check("top_team", result, [("red", 1080)], ex_top_team)
check("idle_teams", result, [("green",)], ex_idle_teams)
summary()
