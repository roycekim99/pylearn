"""
match: structural pattern matching (3.10+)

`match` compares a value against *patterns* — not just "is it equal to 200"
but "is it a list of two items whose first item is 'ping'", or "a dict
with a 'type' key of 'error'". You'll see literal, capture, OR, sequence,
mapping and class patterns, wildcards and guards. You should know lists,
tuples and dicts at a basic level. It replaces towers of `if isinstance`
and `elif cmd[0] == ...` in parsers, event handlers and CLIs.
"""

from dataclasses import dataclass

from toolkit import section, note, demo, todo, check, summary, exercises_block

# match / case is Python 3.10+. Earlier versions raise SyntaxError on it.

# ===========================================================================
# 1. Literal patterns, OR patterns, wildcard
# ===========================================================================
section("1. Literal patterns, OR patterns, wildcard")

def http_text(code):
    match code:
        case 200:
            return "OK"
        case 301 | 302 | 307 | 308:        # `|` means "any of these"
            return "redirect"
        case 404:
            return "not found"
        case _:                            # `_` is the wildcard: matches anything
            return "something else"

demo("http_text(200)")
demo("http_text(418)")
note("Cases are tried top to bottom; the FIRST match wins; no fall-through,",
     "no `break`. Without `case _:` an unmatched value simply does nothing.")

# ===========================================================================
# 2. Capture patterns and guards
# ===========================================================================
section("2. Capture patterns and guards")

# A bare name in a pattern CAPTURES the value (binds a variable). Add `if`
# for a *guard* — the case only matches when the guard is true.
def describe_reading(value):
    match value:
        case None:
            return "no data"
        case int(n) | float(n) if n < 0:   # class pattern + capture + guard
            return f"negative: {n}"
        case int(n) | float(n):
            return f"number: {n}"
        case str(s):
            return f"text: {s!r}"
        case other:                        # a plain name = capture-all (like _)
            return f"unexpected {type(other).__name__}"

demo("describe_reading(-3.5)")
demo("describe_reading('n/a')")
demo("describe_reading(None)")
demo("describe_reading([1, 2])")

# Pitfall: a bare constant name is a CAPTURE, not a comparison.
#     OK = 200
#     case OK: ...        <- binds OK to whatever came in; matches everything.
# Python refuses it: "name capture 'OK' makes remaining patterns unreachable".
# Dotted names ARE compared, so park constants in a class or an Enum:
class Codes:
    OK, GONE = 200, 410

def by_constant(code):
    match code:
        case Codes.OK: return "ok"
        case Codes.GONE: return "gone"
        case _: return "?"

demo("by_constant(410)")

# ===========================================================================
# 3. Sequence patterns
# ===========================================================================
section("3. Sequence patterns")

# Lists and tuples are matched by shape. `*rest` soaks up the remainder.
def run(parts):
    match parts:
        case []:
            return "empty command"
        case ["ls"]:
            return "listing"
        case ["ping", host]:
            return f"pinging {host}"
        case ["cp", src, dst]:
            return f"copy {src} -> {dst}"
        case ["rm", *targets] if targets:
            return f"removing {len(targets)} item(s)"
        case [cmd, *_]:
            return f"unknown command {cmd!r}"

demo("run('ping storage-01'.split())")
demo("run(['cp', 'a.txt', 'b.txt'])")
demo("run(['rm', 'x', 'y', 'z'])")
demo("run(['rm'])")                    # guard fails -> falls to [cmd, *_]
demo("run(('ping', 'build-01'))")           # tuples match sequence patterns too
note("Strings are NOT treated as sequences here: case [a, b] won't match 'ab'.")

# ===========================================================================
# 4. Mapping patterns
# ===========================================================================
section("4. Mapping patterns")

# Dict patterns match on the keys you name; EXTRA keys are ignored.
# `**rest` collects the leftovers if you want them.
def handle(event):
    match event:
        case {"type": "login", "user": user}:
            return f"{user} logged in"
        case {"type": "error", "code": code}:
            return f"error {code}"
        case {"type": "error"}:              # error without a code
            return "error ?"
        case {"type": kind, **rest}:
            return f"{kind} with {sorted(rest)}"
        case _:
            return "ignored"

demo("handle({'type': 'login', 'user': 'admin', 'ip': '10.20.1.9'})")
demo("handle({'type': 'error', 'code': 503})")
demo("handle({'type': 'error'})")
demo("handle({'type': 'metric', 'cpu': 0.3, 'mem': 0.7})")
demo("handle('not a dict')")

# ===========================================================================
# 5. Class patterns
# ===========================================================================
section("5. Class patterns")

@dataclass
class Point:
    x: float
    y: float

# Match on attributes with keyword syntax. Dataclasses also allow the
# positional form Point(0, 0) because they define __match_args__ for you.
# `case Point():` matches any Point; `case Point:` (no parens) is a capture!
def where(p):
    match p:
        case Point(x=0, y=0):
            return "origin"
        case Point(x=0):
            return "on the y-axis"
        case Point(y=0):
            return "on the x-axis"
        case Point(x=x, y=y) if x == y:
            return "on the diagonal"
        case Point():
            return "somewhere"
        case _:
            return "not a point"

demo("where(Point(0, 0))")
demo("where(Point(0, 5))")
demo("where(Point(3, 0))")
demo("where(Point(4, 4))")
demo("where((1, 2))")

# ===========================================================================
# 6. Nesting and `as`
# ===========================================================================
section("6. Nesting and `as`")

# Patterns nest to any depth; `as` names the sub-pattern that matched.
def route(packet):
    match packet:
        case ("deliver", ("storage-01" | "gateway-01") as host, int(port)) if port < 1024:
            return f"privileged port {port} on {host}"
        case ("deliver", host, port):
            return f"{host}:{port}"
        case _:
            return "drop"

demo("route(('deliver', 'storage-01', 22))")
demo("route(('deliver', 'build-01', 22))")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_status_class(code: int) -> str:
    """
    Classify an HTTP status with match: 200-299 -> 'success', 301, 302, 307,
    308 -> 'redirect', 400-499 -> 'client error', 500-599 -> 'server error',
    anything else -> 'unknown'. ex_status_class(404) -> 'client error'.
    Hint: capture into a name and use a guard, e.g. `case int(c) if ...`.
    """
    todo()


def ex_run_command(parts: list) -> str:
    """
    Interpret a command split into words with sequence patterns:
      ['ls']            -> 'listing'
      ['ping', host]    -> 'pinging <host>'
      ['cp', src, dst]  -> 'copy <src> -> <dst>'
      []                -> 'empty'
      anything else     -> 'unknown'
    ex_run_command(['ping', 'storage-01']) -> 'pinging storage-01'.
    """
    todo()


def ex_event_summary(event: dict) -> str:
    """
    Use mapping patterns:
      {'type': 'login', 'user': u}  -> '<u> logged in'
      {'type': 'error', 'code': c}  -> 'error <c>'
      {'type': 'error'}             -> 'error ?'
      anything else                 -> 'ignored'
    ex_event_summary({'type': 'error', 'code': 500, 'x': 1}) -> 'error 500'.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("status 204", ex_status_class, "success", 204)
check("status 302", ex_status_class, "redirect", 302)
check("status 404", ex_status_class, "client error", 404)
check("status 99", ex_status_class, "unknown", 99)
check("run ping", ex_run_command, "pinging storage-01", ["ping", "storage-01"])
check("run cp", ex_run_command, "copy a -> b", ["cp", "a", "b"])
check("run empty", ex_run_command, "empty", [])
check("run unknown", ex_run_command, "unknown", ["ping", "a", "b"])
check("event login", ex_event_summary, "admin logged in", {"type": "login", "user": "admin"})
check("event error code", ex_event_summary, "error 500", {"type": "error", "code": 500, "x": 1})
check("event error no code", ex_event_summary, "error ?", {"type": "error"})
check("event other", ex_event_summary, "ignored", {"kind": "login"})

summary()
