# Strings & text

Text is the universal interface: logs, configs, CLI output, API payloads. This
chapter takes you from "I know `.upper()`" to parsing real log lines, rendering
aligned tables, and never being bitten by `UnicodeDecodeError` again.

Goals:
- reach for the right str method by reflex: strip/split/join/partition/casefold
- write f-strings with alignment, padding, separators and precision, and read
  `str.format` / `%` code from before 2016
- use `re` for search/sub/split with named groups, and know when not to
- explain the difference between str (code points) and bytes, encode/decode
  with UTF-8, and normalise text before comparing it
- combine the tools into recipes: word counts, config parsing, tokenizers,
  diffs and a log-line parser

Read in order: `01_string_methods.py`, `02_formatting.py`, `03_regex.py`,
`04_unicode_and_bytes.py`, `05_text_processing_recipes.py`.

Stuck on an exercise? `_solutions.md` has worked answers — try 15 minutes first.
