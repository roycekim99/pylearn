"""
parameters and transactions: safe writes

Values go into a query as parameters, never by string formatting, and changes
that belong together go in one transaction. You should have done lesson 1.
These two habits prevent the two most expensive database mistakes.
"""

import sqlite3

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. SQL injection
# ===========================================================================
section("1. SQL injection")


def new_db() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER CHECK (balance >= 0));
        INSERT INTO accounts VALUES ('ada', 100), ('bo', 20);
    """)
    return db


db = new_db()
typed = "nobody' OR '1'='1"          # what an attacker types in a name box
unsafe = f"SELECT name FROM accounts WHERE name = '{typed}'"
demo("unsafe")
demo("db.execute(unsafe).fetchall()")       # every account
# A ? is filled in by the database, which treats the value as data only.
demo("db.execute('SELECT name FROM accounts WHERE name = ?', (typed,)).fetchall()")
note("sqlite3 writes ? for a parameter. psycopg (Postgres) writes %s.")

# ===========================================================================
# 2. All or nothing
# ===========================================================================
section("2. All or nothing")


def move(db, source: str, target: str, amount: int) -> None:
    with db:            # commits if the block succeeds, rolls back if it raises
        db.execute("UPDATE accounts SET balance = balance + ? WHERE name = ?", (amount, target))
        db.execute("UPDATE accounts SET balance = balance - ? WHERE name = ?", (amount, source))


BALANCES = "SELECT name, balance FROM accounts ORDER BY name"
move(db, "ada", "bo", 30)
demo("db.execute(BALANCES).fetchall()")
# The first update works, the second breaks the CHECK, so both are undone.
demo("move(db, 'ada', 'bo', 500)")
demo("db.execute(BALANCES).fetchall()")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_balance(db, name: str):
    """Return the balance of `name`, or None if there is no such account."""
    todo()


def ex_upsert(db, name: str, balance: int) -> None:
    """
    Insert the account, or set its balance if the name exists already.
    Commit it. Hint: look up INSERT ... ON CONFLICT ... DO UPDATE.
    """
    todo()


def ex_withdraw(db, name: str, amount: int) -> bool:
    """
    Take `amount` from the account and return True. If that would go below
    zero, or the account does not exist, change nothing and return False.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def upserted():
    db = new_db()
    ex_upsert(db, "ada", 5)
    ex_upsert(db, "cy", 9)
    return db.execute(BALANCES).fetchall()


def withdrawn(name, amount):
    db = new_db()
    ok = ex_withdraw(db, name, amount)
    return ok, db.execute(BALANCES).fetchall()


check("balance", lambda: ex_balance(new_db(), "bo"), 20)
check("balance injection", lambda: ex_balance(new_db(), "x' OR '1'='1"), None)
check("upsert", upserted, [("ada", 5), ("bo", 20), ("cy", 9)])
check("withdraw", withdrawn, (True, [("ada", 60), ("bo", 20)]), "ada", 40)
check("withdraw too much", withdrawn, (False, [("ada", 100), ("bo", 20)]), "bo", 40)
check("withdraw unknown", withdrawn, (False, [("ada", 100), ("bo", 20)]), "zed", 1)
summary()
