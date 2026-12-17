# SQL and Postgres

Services keep their records in a database, and on the job that is very often
Postgres. The SQL you write is nearly the same in SQLite, which ships with
Python, so you practise there and then see what changes for Postgres.

Goals:
- create tables, insert rows and read them back with WHERE, JOIN and GROUP BY
- pass values as parameters so input can never rewrite your query
- use transactions and indexes, and read a query plan

Read in order: `01_queries.py`, `02_parameters_and_transactions.py`,
`03_indexes_and_postgres.py`.

Feeds: FDE roadmap goals 9 (service over SQL), 11 (LLM gateway) and 12 (agent
orchestration).

No installs needed for the exercises. The last section of lesson 3 talks to a
real Postgres if you have one:

    python3 -m pip install "psycopg[binary]"
    export PYLEARN_DATABASE_URL=postgresql://user:password@localhost:5432/mydb

It only creates a temporary table, which Postgres drops when the lesson ends.
Without the package or the variable that section says it was skipped.
