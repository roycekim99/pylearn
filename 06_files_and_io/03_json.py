"""
JSON: dumps/loads, files, and what JSON cannot say

JSON is the lingua franca of APIs and config. This lesson covers the four
functions (dumps/loads for strings, dump/load for files), pretty printing
with indent and sort_keys, ensure_ascii, the type mapping and its holes
(tuples become lists, sets and datetimes fail, int keys become str),
default= for custom objects, object_hook for the way back, and reading
JSONDecodeError. You should know dicts, lists and open().

Why it matters: every REST API, Docker inspect, Home Assistant state and
VS Code setting is JSON. Round-tripping it correctly is a daily task.
"""

import json
import shutil
import tempfile
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. dumps and loads: Python <-> text
# ===========================================================================
section("1. dumps and loads: Python <-> text")

host = {"name": "storage-01", "ip": "10.20.1.5", "up": True, "load": 0.42, "tags": ["nfs", "backup"], "gpu": None}
text = json.dumps(host)
demo("text")                        # one line; True -> true, None -> null
demo("type(text)")
demo("json.loads(text) == host")    # round trip
demo("json.loads('[1, 2.5, \"x\", null, true]')")
note("Mapping: dict<->object, list/tuple->array, str<->string, int/float<->number,",
     "True/False<->true/false, None<->null. Everything else needs help (section 4).")

# ===========================================================================
# 2. Pretty printing and compact output
# ===========================================================================
section("2. Pretty printing and compact output")

print(json.dumps(host, indent=2))             # human-friendly; what you write to config files
demo("json.dumps(host, sort_keys=True)[:40]")  # stable key order -> clean diffs
demo("json.dumps(host, separators=(',', ':'))[:40]")   # tightest form for the wire
demo("json.dumps({'city': 'Zürich', 'k': '日本'})")                    # default escapes non-ASCII
demo("json.dumps({'city': 'Zürich', 'k': '日本'}, ensure_ascii=False)") # keep real UTF-8
note("ensure_ascii=False + encoding='utf-8' on the file is the modern combo.",
     "The escaped form is still valid JSON — just harder to read in an editor.")

# ===========================================================================
# 3. dump and load: files
# ===========================================================================
section("3. dump and load: files")

tmp = Path(tempfile.mkdtemp(prefix="pylearn_"))
path = tmp / "hosts.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump([host], f, indent=2, ensure_ascii=False)    # dump takes the FILE object
demo("path.read_text(encoding='utf-8')[:30]")
with open(path, encoding="utf-8") as f:
    hosts = json.load(f)
demo("hosts[0]['tags']")
# Path shortcut for small files:
demo("json.loads(path.read_text(encoding='utf-8'))[0]['name']")
note("dump/load = file object. dumps/loads = string. The s is for 'string'.")

# ===========================================================================
# 4. What JSON cannot represent
# ===========================================================================
section("4. What JSON cannot represent")

demo("json.loads(json.dumps((1, 2)))")            # tuple goes in, LIST comes out
demo("json.loads(json.dumps({1: 'a', 2: 'b'}))")  # int keys come back as STRINGS
demo("json.dumps({'ports': {22, 80}})")           # TypeError: set
demo("json.dumps({'at': datetime(2026, 12, 2)})") # TypeError: datetime
demo("json.dumps(b'bytes')")                      # TypeError: bytes
demo("json.dumps(float('nan'))")                  # emits NaN — which is NOT valid JSON!
demo("json.dumps(float('nan'), allow_nan=False)") # make it fail loudly instead
demo("json.dumps({'a': 1, 'a': 2})")              # duplicate keys: Python already collapsed them
note("JSON has no comments, no trailing commas, no single quotes, no tuples,",
     "no dates, no sets, no bytes, no int keys. Design your data around that.")

# ===========================================================================
# 5. default= on the way out, object_hook on the way back
# ===========================================================================
section("5. default= on the way out, object_hook on the way back")

@dataclass
class Reading:
    sensor: str
    value: float
    at: datetime

r = Reading("cpu_temp", 61.5, datetime(2026, 12, 2, 10, 15))
demo("json.dumps(r)")                             # TypeError: not serializable

# default is called for any object json does not understand. Return
# something it DOES understand (dict, str, list...).
def to_json(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    if isinstance(obj, set):
        return sorted(obj)
    if hasattr(obj, "__dataclass_fields__"):
        return asdict(obj)              # asdict recurses; datetimes inside hit default again
    raise TypeError(f"cannot serialise {type(obj).__name__}")

encoded = json.dumps(r, default=to_json)
demo("encoded")

# object_hook sees every decoded dict and may replace it. Here we detect our
# datetime field by name; real code uses a marker key like {"__type__": ...}.
def from_json(d):
    if "at" in d and isinstance(d["at"], str):
        d["at"] = datetime.fromisoformat(d["at"])
    return d
back = json.loads(encoded, object_hook=from_json)
demo("back['at'], type(back['at']).__name__")
demo("Reading(**back) == r")
note("default= makes dumping work; the shape you get back is still plain dicts.",
     "Reconstructing objects is YOUR code (object_hook or a from_dict method).")

# ===========================================================================
# 6. Reading errors: JSONDecodeError tells you where
# ===========================================================================
section("6. Reading errors: JSONDecodeError tells you where")

demo("json.loads(\"{'name': 'storage-01'}\")")           # single quotes: invalid
demo("json.loads('{\"a\": 1,}')")                  # trailing comma: invalid
demo("json.loads('')")                             # empty input: Expecting value
try:
    json.loads('{"a": 1, "b": }')
except json.JSONDecodeError as e:
    demo("e.msg, e.lineno, e.colno, e.pos")        # exact position of the problem
demo("issubclass(json.JSONDecodeError, ValueError)")   # so `except ValueError` also works

# ===========================================================================
# 7. Navigating nested JSON safely
# ===========================================================================
section("7. Navigating nested JSON safely")

payload = json.loads("""
{"status": "ok",
 "data": {"hosts": [{"name": "storage-01", "disks": [{"dev": "sda", "pct": 91}]},
                    {"name": "gateway-01"}]}}
""")
demo("payload['data']['hosts'][0]['disks'][0]['pct']")
demo("payload['data']['hosts'][1]['disks']")        # KeyError: gateway-01 has no disks
demo("payload['data']['hosts'][1].get('disks', [])")   # .get with a default survives it
demo("[h['name'] for h in payload.get('data', {}).get('hosts', [])]")
shutil.rmtree(tmp)


def _with_dir(fn):
    d = Path(tempfile.mkdtemp(prefix="pylearn_ex_"))
    try:
        return fn(d)
    finally:
        shutil.rmtree(d)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_pretty(obj) -> str:
    """
    Return obj as JSON with 2-space indent and sorted keys.
    ex_pretty({'b': 1, 'a': [1, 2]}) -> '{\\n  "a": [\\n    1,\\n    2\\n  ],\\n  "b": 1\\n}'
    """
    todo()


def ex_int_keys(text: str) -> dict:
    """
    Parse a JSON object whose keys are numeric strings and return a dict
    with INT keys. ex_int_keys('{"1": "storage-01", "2": "pi"}') -> {1: 'storage-01', 2: 'pi'}
    """
    todo()


def ex_save_load(path, data) -> object:
    """
    Write `data` to `path` as UTF-8 JSON WITHOUT escaping non-ASCII (the
    file must contain the literal characters), then read it back with
    json.load and return the result. For {'city': 'Zürich'} the file bytes
    must contain 'Zürich'.encode('utf-8').
    """
    todo()


def ex_dumps_dates(obj) -> str:
    """
    json.dumps(obj) but datetime values become ISO strings via default=.
    ex_dumps_dates({'at': datetime(2026, 1, 2, 3, 4, 5)}) -> '{"at": "2026-01-02T03:04:05"}'
    """
    todo()


def ex_safe_loads(text: str, fallback):
    """
    Return json.loads(text), or `fallback` if the text is not valid JSON.
    ex_safe_loads('{"a": 1}', {}) -> {'a': 1}; ex_safe_loads('nope', {}) -> {}
    Hint: catch json.JSONDecodeError, nothing broader.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("pretty", ex_pretty, '{\n  "a": [\n    1,\n    2\n  ],\n  "b": 1\n}', {"b": 1, "a": [1, 2]})
check("pretty: empty", ex_pretty, "{}", {})

check("int_keys", ex_int_keys, {1: "storage-01", 2: "pi"}, '{"1": "storage-01", "2": "pi"}')

def _save_load_check(d):
    p = d / "x.json"
    result = ex_save_load(p, {"city": "Zürich"})
    return (result, "Zürich".encode("utf-8") in p.read_bytes())
check("save_load: round trip + raw utf-8", lambda: _with_dir(_save_load_check), ({"city": "Zürich"}, True))

check("dumps_dates", ex_dumps_dates, '{"at": "2026-01-02T03:04:05"}', {"at": datetime(2026, 1, 2, 3, 4, 5)})
check("dumps_dates: plain values untouched", ex_dumps_dates, '{"n": 1}', {"n": 1})

check("safe_loads: valid", ex_safe_loads, {"a": 1}, '{"a": 1}', {})
check("safe_loads: invalid", ex_safe_loads, {}, "nope", {})

summary()
