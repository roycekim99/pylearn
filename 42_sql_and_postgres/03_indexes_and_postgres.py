"""
indexes and Postgres: speed, and the real server

An index is a sorted lookup table the database keeps beside your rows. You
should have done lessons 1 and 2. A missing index is the usual reason a query
that was fine in testing is slow on the customer's data.
"""

import os
import sqlite3

from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

# ===========================================================================
# 1. Read the query plan
# ===========================================================================
section("1. Read the query plan")


def new_db() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, user_id INTEGER, kind TEXT)")
    with db:
        db.executemany("INSERT INTO events (user_id, kind) VALUES (?, ?)",
                       [(n % 500, "click") for n in range(5000)])
    return db


def plan(db, sql: str) -> str:
    return " | ".join(row[-1] for row in db.execute("EXPLAIN QUERY PLAN " + sql))


BY_USER = "SELECT COUNT(*) FROM events WHERE user_id = 7"
db = new_db()
demo("plan(db, BY_USER)")                   # SCAN: reads all 5000 rows
db.execute("CREATE INDEX events_by_user ON events (user_id)")
demo("plan(db, BY_USER)")                   # SEARCH: jumps to the matches
note("An index makes reads faster and writes a little slower, so index what you search.",
     "In Postgres the command is EXPLAIN ANALYZE, which also times the query.")

# ===========================================================================
# 2. What changes in Postgres
# ===========================================================================
section("2. What changes in Postgres")

# Parameters are %s. Ids are written `id SERIAL PRIMARY KEY` (or an identity
# column). Types are strict, and many clients can write at the same time.
psycopg = need("psycopg", '"psycopg[binary]"')
url = os.environ.get("PYLEARN_DATABASE_URL")     # never write a password in code
if psycopg and url:
    try:
        with psycopg.connect(url, connect_timeout=3) as pg:
            pg.execute("CREATE TEMP TABLE pylearn_demo (id SERIAL PRIMARY KEY, name TEXT)")
            pg.execute("INSERT INTO pylearn_demo (name) VALUES (%s)", ("ada",))
            print(" ", pg.execute("SELECT id, name FROM pylearn_demo").fetchall())
    except psycopg.Error as error:
        skip("live Postgres", f"could not use the server ({type(error).__name__})")
elif psycopg:
    skip("live Postgres", "set PYLEARN_DATABASE_URL to try it")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_add_index(db) -> None:
    """
    Create an index so that
    SELECT * FROM events WHERE kind = ? AND user_id = ?
    searches with both columns instead of scanning.
    """
    todo()


def ex_to_postgres(sql: str) -> str:
    """
    Change every ? placeholder to %s, but leave a ? inside '...' alone.
    ex_to_postgres("a = ? AND b = '?'") -> "a = %s AND b = '?'"
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def indexed():
    db = new_db()
    ex_add_index(db)
    text = plan(db, "SELECT * FROM events WHERE kind = 'click' AND user_id = 7")
    return "SEARCH" in text and "kind=?" in text and "user_id=?" in text


check("add_index", indexed, True)
check("to_postgres", ex_to_postgres, "a = %s AND b = %s", "a = ? AND b = ?")
check("to_postgres quoted", ex_to_postgres, "a = %s AND b = '?'", "a = ? AND b = '?'")
summary()
