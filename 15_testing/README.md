# Testing

Code you haven't run is code you don't know works. Tests are how you run it
on purpose, repeatedly, for free. This chapter starts with bare `assert`,
moves through `unittest` (built in) and the pytest conventions everyone
actually uses, then covers doctests, mocking, and how to design tests that
catch real bugs. Every lesson runs its tests inside the lesson, so you can see
exactly what passing and failing look like.

Goals:
- write a test with the arrange / act / assert shape and a name that reads
  like a sentence
- run `unittest` and (if installed) pytest, and read their output
- fake out time, randomness and the network with `unittest.mock` or a
  hand-rolled fake
- think in edge cases and invariants, and do one red-green-refactor loop

Read in order: `01_why_and_what_to_test.py`, `02_unittest.py`,
`03_pytest_style.py`, `04_doctest.py`, `05_mocking_and_fakes.py`,
`06_test_design.py`. pytest is optional; everything here works without it.
