# Files & I/O

Scripts that matter read configs, write logs, parse exports and talk to the
shell. This chapter covers the whole surface: paths, open(), JSON, CSV/INI/TOML,
cleanup with `with`, and the stdin/stdout/exit-code contract that makes a
script a good Unix citizen. Every lesson writes only inside a temporary
directory that it deletes again.

Goals:
- build and inspect paths with `pathlib.Path`, create dirs safely, glob trees
- open files in the right mode, stream big files line by line, never lose data
  to `'w'`
- round-trip data through `json` (and know what JSON cannot hold), read CSV
  with `csv.DictReader`, INI with `configparser`, TOML with `tomllib`
- use `with`, `tempfile`, `shutil`, `os.scandir` and the atomic-write recipe
- read `sys.argv` and `sys.stdin` without hanging, print to stderr, exit with
  a meaningful code

Read in order: `01_pathlib.py`, `02_reading_writing_files.py`, `03_json.py`,
`04_csv_and_structured_text.py`, `05_context_managers_and_resources.py`,
`06_stdin_stdout_and_args.py`.

Stuck on an exercise? `_solutions.md` has worked answers — try 15 minutes first.
