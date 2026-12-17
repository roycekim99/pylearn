"""
json: turning data into text and back

An API sends text. JSON is the format that text is almost always in. You
should know dicts and lists (Chapter 03) and exceptions (Chapter 07). The
trouble in real code is at the edges: dates, missing keys and bodies that are
not JSON at all.
"""

import json
from datetime import date

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. dumps and loads
# ===========================================================================
section("1. dumps and loads")

# dumps = "dump to string", loads = "load from string".
order = {"id": 42, "paid": True, "coupon": None, "items": ("tea", "mug")}
text = json.dumps(order)
demo("text")                              # True -> true, None -> null
back = json.loads(text)
demo("back")
demo("back == order")                     # False: the tuple came back as a list
note("JSON has only objects, arrays, strings, numbers, true, false and null.")

# Keys are always strings in JSON, so int keys change type on the way through.
demo("json.loads(json.dumps({1: 'a'}))")

# ===========================================================================
# 2. Things JSON cannot hold
# ===========================================================================
section("2. Things JSON cannot hold")

demo("json.dumps({'due': date(2030, 1, 31)})")     # TypeError


def encode_extra(value):
    """json calls this for any object it does not know how to write."""
    if isinstance(value, date):
        return value.isoformat()
    raise TypeError(f"cannot encode {type(value).__name__}")


demo("json.dumps({'due': date(2030, 1, 31)}, default=encode_extra)")
print(json.dumps(order, indent=2))        # indent= is for humans, not for wires

# ===========================================================================
# 3. Bad input
# ===========================================================================
section("3. Bad input")

# A failing server often answers with an HTML error page. loads raises
# JSONDecodeError, which is a kind of ValueError.
demo("json.loads('<html>502 Bad Gateway</html>')")
demo("json.loads('{\"a\": 1,}')")          # trailing commas are not allowed
demo("back.get('total', 0)")              # .get for keys that may be missing

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_parse_or_none(text: str):
    """
    Return the decoded value of `text`, or None when it is not valid JSON.
    ex_parse_or_none('{"a": 1}') -> {'a': 1}
    ex_parse_or_none('<html>') -> None
    """
    todo()


def ex_order_total(body: str) -> float:
    """
    `body` is JSON like {"items": [{"price": 4.5, "qty": 2}]}. Return the total.
    A missing "qty" means 1. A missing "items" means a total of 0.
    ex_order_total('{"items": [{"price": 4.5, "qty": 2}, {"price": 1}]}') -> 10.0
    """
    todo()


def ex_to_wire(record: dict) -> str:
    """
    Encode `record` as compact JSON (no spaces) with keys sorted, writing any
    date as 'YYYY-MM-DD'.
    ex_to_wire({"b": 1, "a": date(2030, 1, 2)}) -> '{"a":"2030-01-02","b":1}'
    Hint: look up the `separators` and `sort_keys` arguments of json.dumps.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("parse_or_none good", ex_parse_or_none, {"a": 1}, '{"a": 1}')
check("parse_or_none bad", ex_parse_or_none, None, "<html>")
check("order_total", ex_order_total, 10.0,
      '{"items": [{"price": 4.5, "qty": 2}, {"price": 1}]}')
check("order_total empty", ex_order_total, 0, "{}")
check("to_wire", ex_to_wire, '{"a":"2030-01-02","b":1}', {"b": 1, "a": date(2030, 1, 2)})
summary()
