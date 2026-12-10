# Stdlib tour

Python ships with "batteries included". This chapter walks the batteries you
will actually reach for every week: smarter containers, dates and clocks,
numbers that don't lie, enums, logging, command-line parsing, and talking to
the operating system. Nothing here needs `pip`.

Goals:
- replace hand-rolled counting/grouping code with `collections`
- handle dates, timezones and elapsed time without the classic bugs
- know when `float` is wrong and `Decimal`/`Fraction` is right
- swap string constants for `Enum`, `print()` for `logging`
- build a real CLI with `argparse` and run other programs with `subprocess`

Read in order: `01_collections.py`, `02_datetime_and_time.py`,
`03_math_random_statistics.py`, `04_enum_and_constants.py`, `05_logging.py`,
`06_argparse_and_cli.py`, `07_subprocess_os_sys.py`.

Interview problem, after the lessons: top_k_frequent_elements.
Solve them in `problems/`, then run `python3 learn.py test 14 <name>`.
