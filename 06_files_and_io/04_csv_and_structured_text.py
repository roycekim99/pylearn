"""
CSV, INI and TOML: structured text from the stdlib

Not everything is JSON. This lesson covers the csv module (reader/writer,
DictReader/DictWriter, dialects, quoting, and why newline='' matters),
configparser for INI files, tomllib (3.11+) for reading pyproject-style
TOML, and why YAML is not here. You should know open(), dicts and lists.

Why it matters: exports from spreadsheets, router configs and Python's own
pyproject.toml are the files you will actually be handed.
"""

import configparser
import csv
import io
import shutil
import tempfile
import tomllib                      # 3.11+ — read-only TOML parser
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

tmp = Path(tempfile.mkdtemp(prefix="pylearn_"))

# ===========================================================================
# 1. Why not split(',')
# ===========================================================================
section("1. Why not split(',')")

row = 'storage-01,"NFS, backup storage",10.20.1.5'
demo("row.split(',')")                          # the quoted comma breaks it
demo("next(csv.reader([row]))")                 # csv understands quoting
# csv.reader takes any iterable of lines: a file object, a list, StringIO.
data = "host,role,ip\nstorage-01,NFS storage,10.20.1.5\ngateway-01,\"HA, Gitea\",10.20.1.3\n"
for fields in csv.reader(io.StringIO(data)):
    print("   ", fields)
note("Every field is a str. '10.20.1.5' stays text; numbers need int()/float().")

# ===========================================================================
# 2. DictReader and DictWriter
# ===========================================================================
section("2. DictReader and DictWriter")

for rec in csv.DictReader(io.StringIO(data)):   # first row becomes the keys
    print("   ", rec)
rows = [{"host": "storage-01", "load": 0.42}, {"host": "app-01", "load": 1.8}]
path = tmp / "load.csv"
# newline='' is REQUIRED: csv writes its own \r\n line endings; without it
# text mode would translate \n again and you get blank lines on Windows.
with open(path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["host", "load"])
    w.writeheader()
    w.writerows(rows)
demo("path.read_bytes()")                       # note the \r\n: csv's default lineterminator
with open(path, newline="", encoding="utf-8") as f:
    demo("[r['load'] for r in csv.DictReader(f)]")     # strings again!
demo("csv.DictWriter(io.StringIO(), fieldnames=['a']).writerow({'a': 1, 'b': 2})")  # ValueError: extra key
note("extrasaction='ignore' drops unknown keys; restval= fills missing ones.")

# ===========================================================================
# 3. Dialects and quoting
# ===========================================================================
section("3. Dialects and quoting")

tsv = "host\tnote\nstorage-01\tsays \"hi\"\n"
demo("list(csv.reader(io.StringIO(tsv), delimiter='\\t'))")
buf = io.StringIO()
csv.writer(buf, quoting=csv.QUOTE_ALL).writerow(["storage-01", 1, "a,b"])
demo("buf.getvalue()")
buf = io.StringIO()
csv.writer(buf, quoting=csv.QUOTE_NONNUMERIC).writerow(["storage-01", 1, 2.5])
demo("buf.getvalue()")                          # strings quoted, numbers bare
demo("next(csv.reader(['\"storage-01\",1,2.5'], quoting=csv.QUOTE_NONNUMERIC))")  # unquoted -> float
buf = io.StringIO()
csv.writer(buf).writerow(['say "hi"'])
demo("buf.getvalue()")                          # quotes are doubled, not backslashed
demo("csv.Sniffer().sniff('a;b;c\\n1;2;3\\n').delimiter")   # guess an unknown dialect
note("Excel exports often start with a UTF-8 BOM: open with encoding='utf-8-sig'.",
     "Fields with embedded newlines are legal CSV — another reason for newline=''.")

# ===========================================================================
# 4. configparser: INI files
# ===========================================================================
section("4. configparser: INI files")

ini = """
[DEFAULT]
timeout = 5
retries = 3

[storage-01]
host = 10.20.1.5
retries = 10

[app-01]
host = 10.20.1.31
gpu = yes
log = %(host)s.log
"""
cfg = configparser.ConfigParser()
cfg.read_string(ini)                            # cfg.read(path) for files
demo("cfg.sections()")                          # DEFAULT is not listed
demo("cfg['storage-01']['host']")
demo("cfg['storage-01']['timeout']")                   # inherited from DEFAULT
demo("cfg['storage-01'].getint('retries')")            # typed getters: getint/getfloat/getboolean
demo("cfg['app-01'].getboolean('gpu')")         # yes/no/on/off/true/false/1/0
demo("cfg['app-01']['log']")                    # %(name)s interpolation within the section
demo("cfg['storage-01'].get('gpu', fallback='no')")
demo("cfg['gateway-01']")                            # KeyError on a missing section
demo("cfg['storage-01']['Host']")                      # option names are case-insensitive
with open(tmp / "out.ini", "w", encoding="utf-8") as f:
    cfg.write(f)
demo("(tmp / 'out.ini').read_text(encoding='utf-8').splitlines()[:3]")
note("A literal % in a value must be written %% — or create",
     "ConfigParser(interpolation=None) to switch interpolation off.")

# ===========================================================================
# 5. tomllib: reading TOML (3.11+)
# ===========================================================================
section("5. tomllib: reading TOML (3.11+)")

toml = """
title = "monitor"
debug = false
started = 2026-12-02T09:05:00
ports = [8080, 8443]

[servers.storage-01]
ip = "10.20.1.5"
port = 2049

[servers.app-01]
ip = "10.20.1.31"
port = 11434
"""
conf = tomllib.loads(toml)
demo("conf['title'], conf['debug']")
demo("type(conf['started']).__name__")          # TOML has real datetimes
demo("conf['ports']")                           # typed arrays
demo("conf['servers']['app-01']['port']")       # nested tables -> nested dicts
demo("{name: s['port'] for name, s in conf['servers'].items()}")
with open(tmp / "c.toml", "wb") as f:           # tomllib.load wants BINARY mode
    f.write(toml.encode("utf-8"))
with open(tmp / "c.toml", "rb") as f:
    demo("tomllib.load(f)['title']")
demo("tomllib.loads('x = ')")                   # TOMLDecodeError with line/column
note("tomllib only READS. To write TOML you need a third-party package",
     "(tomli-w). TOML is what pyproject.toml uses — chapter 08.")

# ===========================================================================
# 6. YAML is not in the stdlib
# ===========================================================================
section("6. YAML is not in the stdlib")

note("Docker Compose, Home Assistant and Kubernetes use YAML, but Python",
     "ships no parser. Install PyYAML (`pip install pyyaml`) and ALWAYS call",
     "yaml.safe_load — plain load() can construct arbitrary objects.",
     "For your own config files prefer TOML or JSON: fewer surprises",
     "(YAML parses `no` as False and `1:30` as 90 seconds in older versions).")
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

def ex_csv_to_dicts(text: str) -> list:
    """
    Parse CSV text (first row = header) into a list of dicts.
    ex_csv_to_dicts('a,b\\n1,"x,y"\\n') -> [{'a': '1', 'b': 'x,y'}]
    Hint: io.StringIO turns the text into something csv can read.
    """
    todo()


def ex_write_csv(path, rows: list) -> None:
    """
    Write rows (a non-empty list of dicts with identical keys) to path as
    CSV with a header row, so that csv.DictReader reads them back equal.
    Fields containing commas must survive (csv handles quoting if you let it).
    """
    todo()


def ex_sum_column(path, column: str) -> float:
    """
    Return the sum of a numeric column in a CSV file with a header.
    For 'host,load\\nstorage-01,0.5\\npi,1.5\\n' and column 'load' -> 2.0.
    """
    todo()


def ex_ini_int(text: str, section: str, key: str, default: int) -> int:
    """
    Parse INI text and return the integer value of key in section, or
    default if the section or key is missing.
    ex_ini_int('[storage-01]\\nport = 2049\\n', 'storage-01', 'port', 0) -> 2049
    Hint: SectionProxy.getint accepts fallback=; missing SECTIONS raise KeyError
    unless you check `section in cfg` (or use cfg.getint(section, key, fallback=)).
    """
    todo()


def ex_toml_ports(text: str) -> dict:
    """
    Given TOML with tables under [servers.<name>] each having a `port`,
    return {name: port}. '[servers.storage-01]\\nport = 2049\\n' -> {'storage-01': 2049}
    No servers table at all -> {}.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("csv_to_dicts", ex_csv_to_dicts, [{"a": "1", "b": "x,y"}], 'a,b\n1,"x,y"\n')
check("csv_to_dicts: header only", ex_csv_to_dicts, [], "a,b\n")

def _write_check(d):
    p = d / "out.csv"
    rows = [{"host": "storage-01", "role": "NFS, backup"}, {"host": "pi", "role": "HA"}]
    ex_write_csv(p, rows)
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f)) == rows
check("write_csv: round trip with comma", lambda: _with_dir(_write_check), True)

def _sum_check(d):
    p = d / "load.csv"
    p.write_text("host,load\nstorage-01,0.5\npi,1.5\n", encoding="utf-8")
    return ex_sum_column(p, "load")
check("sum_column", lambda: _with_dir(_sum_check), 2.0)

check("ini_int", ex_ini_int, 2049, "[storage-01]\nport = 2049\n", "storage-01", "port", 0)
check("ini_int: missing key", ex_ini_int, 22, "[storage-01]\nport = 2049\n", "storage-01", "ssh", 22)
check("ini_int: missing section", ex_ini_int, -1, "[storage-01]\nport = 2049\n", "pi", "port", -1)

check("toml_ports", ex_toml_ports, {"storage-01": 2049, "pi": 22},
      "[servers.storage-01]\nport = 2049\n[servers.pi]\nport = 22\n")
check("toml_ports: none", ex_toml_ports, {}, 'title = "x"\n')

summary()
