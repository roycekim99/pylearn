"""
The walrus (:=) and flat-flow idioms

Small habits that make control flow read cleanly: assignment expressions
(`:=`, 3.8+) in `while`, `if` and comprehensions; early return; replacing
flag variables with `for/else`, `any()` and `next()`; and what `pass`,
`...` and `continue` are each for. You should have done lessons 01-03.
These idioms are the difference between code reviewers nodding and code
reviewers sighing.
"""

import io
import re

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The walrus: assign AND use in one expression
# ===========================================================================
section("1. The walrus: assign AND use in one expression")

# `name := value` assigns like `=` but is an EXPRESSION, so it can live
# inside a condition. Classic use: test a result you also need afterwards.
log_line = "2026-12-02 10:37 storage-01  disk 91%"

# Without walrus: two statements, the match is computed then tested.
m = re.search(r"(\d+)%", log_line)
if m:
    print(f"  usage {m.group(1)}% (two-step)")

# With walrus: one step. The parentheses are required at statement level.
if (m := re.search(r"(\d+)%", log_line)):
    print(f"  usage {m.group(1)}% (walrus)")

# Also handy when a length/count is used both for the test and the message:
hosts = ["storage-01", "gateway-01", "app-01", "build-01", "kiosk"]
if (n := len(hosts)) > 3:
    print(f"  {n} hosts is a lot for one person")

demo("(n := 5) ** 2")          # as an expression it yields the value assigned
demo("n")                      # ...and the name sticks around afterwards
demo("compile('n := 6', '<s>', 'exec')")   # bare statement form is a SyntaxError

# ===========================================================================
# 2. Walrus in while: the read-until-empty loop
# ===========================================================================
section("2. Walrus in while: the read-until-empty loop")

# The pattern `while chunk := stream.read(4):` replaces the clunky
#     chunk = stream.read(4)
#     while chunk:
#         ...
#         chunk = stream.read(4)   # duplicated line = classic bug source
stream = io.StringIO("storage-01,gateway-01,app-01")      # an in-memory file
while chunk := stream.read(4):
    print(f"  chunk {chunk!r}")

# The same idea with next() and a sentinel:
it = iter([3, 1, 4, 1, 5])
total = 0
while (x := next(it, None)) is not None:
    total += x
demo("total")

# ===========================================================================
# 3. Walrus in comprehensions: compute once, use twice
# ===========================================================================
section("3. Walrus in comprehensions: compute once, use twice")

def disk_usage(host):              # pretend this is slow (ssh + df)
    return {"storage-01": 91, "gateway-01": 40, "app-01": 78}.get(host, 0)

# Without walrus the expensive call runs twice per item:
demo("{h: disk_usage(h) for h in hosts if disk_usage(h) > 50}")
# With walrus it runs once:
demo("{h: u for h in hosts if (u := disk_usage(h)) > 50}")
note("Rule of thumb: use := only when it removes a repeated call or a",
     "duplicated line. If it just saves one line, don't.")

# ===========================================================================
# 4. Early return instead of nesting
# ===========================================================================
section("4. Early return instead of nesting")

def pick_backup_target(hosts, free_gb):
    # Guards first: handle "nothing to do" and leave.
    if not hosts:
        return None
    for h in hosts:
        if free_gb.get(h, 0) >= 100:
            return h               # found one — leave immediately
    return None                    # the happy path falls through to the default

demo("pick_backup_target(['gateway-01', 'storage-01'], {'gateway-01': 20, 'storage-01': 800})")
demo("pick_backup_target([], {})")

# ===========================================================================
# 5. Kill the flag variable
# ===========================================================================
section("5. Kill the flag variable")

readings = [0.4, 1.7, 0.9, 3.2]

# The flag version. Works, but `found` is bookkeeping, not logic.
found = False
for r in readings:
    if r > 3:
        found = True
        break
demo("found")

# Three flag-free alternatives — pick the one that reads best:
demo("any(r > 3 for r in readings)")                  # yes/no
demo("next((r for r in readings if r > 3), None)")    # the item itself (or default)
for r in readings:                                    # for/else when you need the body
    if r > 3:
        print(f"  first over 3: {r}")
        break
else:
    print("  nothing over 3")

demo("all(r < 5 for r in readings)")
demo("any([])")                                       # vacuous: nothing is True
demo("all([])")                                       # vacuous: nothing is False

# ===========================================================================
# 6. pass, ..., continue
# ===========================================================================
section("6. pass, ..., continue")

# `pass` = "do nothing, syntactically I need a statement here".
class NotReadyYet:              # a placeholder class body
    pass

# `...` (Ellipsis) is a real object; people use it as a stub body too,
# especially in type stubs and abstract methods. It reads as "fill in later".
def planned_feature():
    ...

demo("planned_feature()")
demo("...")

# `continue` as a guard INSIDE loops keeps the main body flat:
for h in hosts:
    if h.startswith("t"):
        continue                   # skip, no else needed
    if disk_usage(h) == 0:
        continue
    print(f"  {h}: {disk_usage(h)}%")

# Anti-pattern: an `if` whose only job is `pass`.
#     if ok:
#         pass
#     else:
#         handle()
# Invert the condition instead:  if not ok: handle()
note("Every `pass` in a finished file is a question: why is this block empty?")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_first_long_word(words: list, n: int) -> str | None:
    """
    Return the first word longer than n characters, or None. No flag
    variable — use next() with a default, or for/else.
    ex_first_long_word(['app-01', 'storage-01', 'gateway-01'], 6) -> 'storage-01'.
    """
    todo()


def ex_squares_below(limit: int) -> list:
    """
    Return [0, 1, 4, 9, ...] with every square strictly below limit, using
    a while loop whose condition uses the walrus. ex_squares_below(10)
    -> [0, 1, 4, 9]. ex_squares_below(0) -> [].
    """
    todo()


def ex_lengths_over(words: list, n: int) -> dict:
    """
    Dict of word -> len(word) for words whose length is > n, computed in
    ONE dict comprehension that calls len() only once per word (walrus).
    ex_lengths_over(['app-01', 'storage-01'], 6) -> {'storage-01': 10}.
    """
    todo()


def ex_port_report(ports: list) -> str:
    """
    'none' for an empty list; 'all privileged' if every port < 1024;
    'all user' if every port >= 1024; otherwise 'mixed'. Use early returns
    and any()/all() — no flags. ex_port_report([22, 80, 8080]) -> 'mixed'.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("first_long_word", ex_first_long_word, "storage-01", ["app-01", "storage-01", "gateway-01"], 6)
check("first_long_word none", ex_first_long_word, None, ["a", "bb"], 5)
check("squares_below 10", ex_squares_below, [0, 1, 4, 9], 10)
check("squares_below 0", ex_squares_below, [], 0)
check("squares_below 1", ex_squares_below, [0], 1)
check("lengths_over", ex_lengths_over, {"storage-01": 10}, ["app-01", "storage-01"], 6)
check("lengths_over empty", ex_lengths_over, {}, [], 0)
check("port_report mixed", ex_port_report, "mixed", [22, 80, 8080])
check("port_report privileged", ex_port_report, "all privileged", [22, 80])
check("port_report user", ex_port_report, "all user", [8080, 9090])
check("port_report none", ex_port_report, "none", [])

summary()
