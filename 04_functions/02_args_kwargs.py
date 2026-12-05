"""
*args, **kwargs, keyword-only and positional-only

How functions accept any number of arguments, how to force callers to
use keywords (`*`) or forbid them (`/`), how to unpack a list/dict INTO
a call, and how wrappers forward everything they receive. You should
know lesson 01 and tuple/dict basics. Every decorator, every `super()`
call and half the stdlib signatures use these.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. *args: any number of positional arguments
# ===========================================================================
section("1. *args: any number of positional arguments")

# A parameter named *args collects EXTRA positional arguments into a tuple.
# The name `args` is convention; the star is the syntax.
def mean(*nums):
    return sum(nums) / len(nums) if nums else 0.0

demo("mean(1, 2, 3)")
demo("mean()")
demo("mean(4)")

def log(level, *parts):              # normal params first, then *args
    return f"[{level}] " + " ".join(str(p) for p in parts)

demo("log('INFO', 'storage-01', 'up', 99.9)")
demo("log('INFO')")                  # parts is an empty tuple

# ===========================================================================
# 2. **kwargs: any number of keyword arguments
# ===========================================================================
section("2. **kwargs: any number of keyword arguments")

# **kwargs collects EXTRA keyword arguments into a dict (insertion order).
def tag(name, **attrs):
    inner = " ".join(f'{k}="{v}"' for k, v in attrs.items())
    return f"<{name} {inner}>" if attrs else f"<{name}>"

demo("tag('a', href='/status', cls='btn')")
demo("tag('br')")

def show(*args, **kwargs):           # the "accept anything" signature
    return f"args={args} kwargs={kwargs}"

demo("show(1, 'two', x=3, y=4)")
demo("show()")
note("Parameter order is fixed: normal, *args, keyword-only, **kwargs.")

# ===========================================================================
# 3. Keyword-only (*) and positional-only (/)
# ===========================================================================
section("3. Keyword-only (*) and positional-only (/)")

# Everything after a bare `*` must be passed by keyword. Use it for
# options whose meaning isn't obvious from position.
def deploy(service, *, dry_run=False, replicas=1):
    return f"{service}: replicas={replicas} dry_run={dry_run}"

demo("deploy('immich', replicas=3)")
demo("deploy('immich', True)")       # TypeError: must say dry_run=True
demo("deploy('immich', dry_run=True)")

# Everything before `/` must be positional (3.8+). Builtins use this:
# len(obj) can't be called as len(obj=x). It lets you rename parameters
# later without breaking callers, and avoids clashes with **kwargs keys.
def distance(x, y, /, unit="m"):
    return f"{(x * x + y * y) ** 0.5:.1f}{unit}"

demo("distance(3, 4)")
demo("distance(3, 4, unit='km')")
demo("distance(x=3, y=4)")           # TypeError: positional-only
demo("len(obj=[1, 2])")              # same rule in the stdlib

def full(a, b, /, c, *, d, **rest):  # all the markers at once
    return (a, b, c, d, rest)

demo("full(1, 2, 3, d=4, e=5)")
demo("full(1, 2, c=3, d=4)")

# ===========================================================================
# 4. Unpacking INTO a call
# ===========================================================================
section("4. Unpacking INTO a call")

# The stars work on the calling side too: *seq spreads items as positional
# arguments, **mapping spreads pairs as keyword arguments.
coords = [3, 4]
demo("distance(*coords)")
opts = {"dry_run": True, "replicas": 2}
demo("deploy('immich', **opts)")
rows = [(1, 2, 3), (4, 5, 6)]
demo("list(zip(*rows))")             # the transpose trick explained: zip((1,2,3),(4,5,6))
demo("print(*['a', 'b', 'c'], sep='-')")   # print takes *args; returns None
demo("max(*[7, 2, 9])")
demo("deploy('x', **{'replicas': 2}, dry_run=True)")   # mixing is fine
demo("deploy('x', replicas=1, **{'replicas': 2})")     # duplicate -> TypeError

# ===========================================================================
# 5. Forwarding: wrappers that don't care about the signature
# ===========================================================================
section("5. Forwarding: wrappers that don't care about the signature")

# A wrapper receives *args, **kwargs and passes them on untouched. This
# is the skeleton of every decorator (chapter 12).
def timed(fn, *args, **kwargs):
    import time
    t0 = time.perf_counter()
    result = fn(*args, **kwargs)
    return result, f"{(time.perf_counter() - t0) * 1000:.3f} ms"

demo("timed(deploy, 'immich', replicas=2)[0]")
demo("timed(sorted, [3, 1, 2], reverse=True)[0]")

# ===========================================================================
# 6. Pitfalls
# ===========================================================================
section("6. Pitfalls")

demo("show(**{'1': 'x'})")           # keys must be str — this one is, so fine
demo("show(**{1: 'x'})")             # non-str key -> TypeError
demo("show(*'abc')")                 # a string is an iterable of characters!
demo("mean(*[])")                    # empty unpack = no arguments at all
note("Don't write *args/**kwargs 'just in case'. Explicit parameters document",
     "themselves; use the stars for genuinely variable or forwarded inputs.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_longest(*words: str) -> str:
    """Return the longest of any number of words ('' if none given; first
    wins ties). ex_longest('hv-01', 'storage-01', 'app-01') -> 'storage-01'."""
    todo()


def ex_html(name: str, **attrs) -> str:
    """
    Build an HTML tag: ex_html('a', href='/x', id='l') -> '<a href="/x" id="l">'.
    No attrs -> '<a>'. Keep keyword order.
    """
    todo()


def ex_connect(host: str, *, port: int = 22, user: str = "admin") -> str:
    """
    Return 'user@host:port'. port and user must be KEYWORD-ONLY: calling
    ex_connect('storage-01', 2222) must raise TypeError. ex_connect('storage-01') ->
    'admin@storage-01:22'. (The checks call it positionally to make sure.)
    """
    todo()


def ex_call(fn, args: list, kwargs: dict):
    """Call fn with the given positional list and keyword dict and return
    its result. ex_call(max, [1, 5, 2], {}) -> 5;
    ex_call(sorted, [[3, 1]], {'reverse': True}) -> [3, 1]."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _raises(exc_type, fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except exc_type:
        return True
    return False


check("longest", ex_longest, "storage-01", "hv-01", "storage-01", "app-01")
check("longest tie -> first", ex_longest, "abc", "abc", "xyz")
check("longest none", ex_longest, "")
check("html attrs", ex_html, '<a href="/x" id="l">', "a", href="/x", id="l")
check("html bare", ex_html, "<br>", "br")
check("connect default", ex_connect, "admin@storage-01:22", "storage-01")
check("connect keywords", ex_connect, "admin@storage-01:2222", "storage-01", port=2222, user="admin")
check("connect rejects positional port", lambda: (ex_connect("storage-01"), _raises(TypeError, ex_connect, "storage-01", 2222))[1], True)
check("call max", ex_call, 5, max, [1, 5, 2], {})
check("call sorted reverse", ex_call, [3, 1], sorted, [[3, 1]], {"reverse": True})

summary()
