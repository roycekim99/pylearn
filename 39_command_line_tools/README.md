# Command line tools

Chapter 14 showed you `argparse`. This chapter turns a script into a tool that
other people and other programs can rely on: subcommands, clean output, exit
codes, settings from the environment, and tests.

Goals:
- give a tool subcommands and helpful errors
- send results to stdout, messages to stderr, and pick the right exit code
- read settings from flags, then the environment, then a default
- write `main(argv)` so a test can call it

Read in order: `01_subcommands.py`, `02_streams_and_exit_codes.py`,
`03_settings_and_testing.py`.

Feeds: FDE roadmap goal 1 (Python command line tool, FDE course chapter 1).

No installs needed.
