"""
Missing values: sentinels and safe defaults

"No value" is harder than it looks when None, 0 and "" can all be real
answers. You should know truthiness (Chapter 01) and function defaults
(Chapter 04). In real code this is behind many quiet bugs, such as a port
number of 0 or an empty name being replaced by a default.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The `or` default, and when it lies
# ===========================================================================
section("1. The `or` default, and when it lies")

def retries_or(retries=None):
    return retries or 3                 # "use 3 if nothing was given"

demo("retries_or()")
demo("retries_or(5)")
demo("retries_or(0)")                   # 3! zero is falsy, so it was thrown away

def retries_none(retries=None):
    return 3 if retries is None else retries

demo("retries_none(0)")
note("Use `x or default` only when every falsy value really means 'missing'.")

# ===========================================================================
# 2. When None is a real value: make your own sentinel
# ===========================================================================
section("2. When None is a real value: make your own sentinel")

# object() makes a thing that is equal to nothing but itself. Nobody outside
# can pass it by accident. Test it with `is`.
_MISSING = object()
settings = {"proxy": None, "port": 8080}

def get_setting(name, default=_MISSING):
    if name in settings:
        return settings[name]
    if default is _MISSING:
        raise KeyError(name)
    return default

demo("get_setting('proxy')")            # None, a real stored value
demo("get_setting('user', None)")       # None, because you asked for it
demo("get_setting('user')")             # KeyError, because you gave no default

# ===========================================================================
# 3. A sentinel that prints nicely
# ===========================================================================
section("3. A sentinel that prints nicely")

demo("type(_MISSING).__name__")         # help() would show <object object at 0x...>

class _Unset:
    def __repr__(self):
        return "<unset>"

UNSET = _Unset()

def rename(host, new_name=UNSET):
    return f"{host} unchanged" if new_name is UNSET else f"{host} -> {new_name!r}"

demo("rename('app-01')")
demo("rename('app-01', None)")
demo("UNSET")

# ===========================================================================
# 4. default= on min, max and next
# ===========================================================================
section("4. default= on min, max and next")

temps = []
demo("max(temps)")                      # ValueError on empty input
demo("max(temps, default=0)")
demo("min((t for t in [45, 71] if t > 90), default=None)")

hosts = ["app-01", "storage-01"]
demo("next((h for h in hosts if h.startswith('storage')), 'none found')")

# dict.pop takes a default too: "remove it if it is there".
demo("settings.pop('user', None)")
demo("sorted(settings)")

# ===========================================================================
# 5. The first value that is not None
# ===========================================================================
section("5. The first value that is not None")

# A common ladder: command line beats environment beats built-in default.
def first_set(*values):
    return next((v for v in values if v is not None), None)

from_cli, from_env, built_in = None, 0, 30
demo("from_cli or from_env or built_in")        # 30: the 0 was skipped
demo("first_set(from_cli, from_env, built_in)") # 0

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_page_size(size=None) -> int:
    """
    Return size, or 50 if size is None. A size of 0 must stay 0.
    """
    todo()


def ex_first_not_none(*values):
    """
    The first argument that is not None, or None if there is none.
    ex_first_not_none(None, False, 2) -> False.
    """
    todo()


def ex_longest(words: list) -> str:
    """
    The longest word, or "" for an empty list. Use max with key= and default=.
    """
    todo()


def ex_lookup(d: dict, key, *default):
    """
    Return d[key]. If the key is missing, return default[0] when one was
    given (it may be None), otherwise raise KeyError.
    The *default trick: an empty tuple means "nothing was passed".
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _raises_key_error():
    try:
        ex_lookup({}, "x")
    except KeyError:
        return True
    return False


check("page_size default", ex_page_size, 50)
check("page_size zero", ex_page_size, 0, 0)
check("first_not_none", ex_first_not_none, False, None, False, 2)
check("first_not_none nothing", ex_first_not_none, None, None, None)
check("longest", ex_longest, "storage", ["app", "storage", "hv"])
check("longest empty", ex_longest, "", [])
check("lookup default None", ex_lookup, None, {}, "x", None)
check("lookup stored None", ex_lookup, None, {"x": None}, "x", 9)
check("lookup raises", _raises_key_error, True)

summary()
