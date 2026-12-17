"""
Text processing recipes: putting the string tools together

Small, complete recipes you will reuse: word frequency (with a preview of
collections.Counter), parsing key=value config text, a tokenizer built on
re.finditer, textwrap for terminal output, string.Template for reports,
difflib for 'what changed' and 'did you mean', and finally a tiny log-line
parser that combines all of it. You should have done lessons 01-04.

Why it matters: real scripts are 10% algorithm and 90% turning messy text
into structured data and back. These are the patterns that do it.
"""

import difflib
import re
import textwrap
from collections import Counter
from string import Template

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Word frequency — and a preview of Counter
# ===========================================================================
section("1. Word frequency — and a preview of Counter")

text = "The STORAGE01 is up. The Pi is up. The App01 is... up, mostly."
# Step 1: normalise case. Step 2: pull out words (letters/digits/apostrophes
# only) so punctuation does not create 'up.' and 'up,' as separate words.
words = re.findall(r"[a-z0-9']+", text.casefold())
demo("words[:6]")

# The manual way — a dict of counts. You will see this pattern everywhere.
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
demo("counts['the'], counts['up']")

# The stdlib way: Counter is a dict subclass that does exactly this.
freq = Counter(words)
demo("freq.most_common(3)")
demo("freq['app01'], freq['missing']")      # missing keys count 0, no KeyError
note("Counter lives in chapter 14 (stdlib tour); you only need most_common() now.")

# ===========================================================================
# 2. Parsing key=value config text
# ===========================================================================
section("2. Parsing key=value config text")

config_text = """
# monitor.conf — lines starting with # are comments
host = app-01.local
port=8080
debug = true            # trailing comments are allowed
greeting = a = b        # value contains '='
"""

def parse_config(src: str) -> dict:
    result = {}
    for lineno, line in enumerate(src.splitlines(), start=1):
        line = line.partition("#")[0].strip()      # drop comments, then whitespace
        if not line:
            continue                               # blank or comment-only line
        key, sep, value = line.partition("=")
        if not sep:
            raise ValueError(f"line {lineno}: expected key=value, got {line!r}")
        result[key.strip()] = value.strip()
    return result

cfg = parse_config(config_text)
demo("cfg")
# Values are strings. Convert at the edge, with a clear rule per key:
demo("int(cfg['port'])")
demo("cfg['debug'].casefold() in ('1', 'true', 'yes', 'on')")
demo("parse_config('oops no equals')")

# ===========================================================================
# 3. A tokenizer with re.finditer and named groups
# ===========================================================================
section("3. A tokenizer with re.finditer and named groups")

# Alternation of named groups; m.lastgroup tells you WHICH branch matched.
# Order matters: longer/more specific alternatives first.
TOKEN = re.compile(r"""
    (?P<NUM>\d+(?:\.\d+)?) |
    (?P<NAME>[A-Za-z_]\w*) |
    (?P<OP>[-+*/()=]) |
    (?P<WS>\s+) |
    (?P<BAD>.)
""", re.VERBOSE)

def tokenize(src: str) -> list:
    out = []
    for m in TOKEN.finditer(src):
        kind = m.lastgroup
        if kind == "WS":
            continue
        if kind == "BAD":
            raise SyntaxError(f"unexpected {m.group()!r} at column {m.start()}")
        out.append((kind, m.group()))
    return out

demo("tokenize('load = 1.5 * (cpus - 1)')")
demo("tokenize('a $ b')")
note("This shape — one regex, finditer, dispatch on lastgroup — scales to",
     "real lexers. The `tokenize` module in the stdlib uses it for Python itself.")

# ===========================================================================
# 4. textwrap: paragraphs that fit a terminal
# ===========================================================================
section("4. textwrap: paragraphs that fit a terminal")

para = ("The lab server runs a small monitor: it checks every host, writes a log "
        "and sends you a message. It mounts the storage box over NFS for reports.")
print(textwrap.fill(para, width=48))
print()
print(textwrap.fill(para, width=48, initial_indent="  * ", subsequent_indent="    "))
demo("textwrap.shorten(para, width=40, placeholder=' …')")
demo("textwrap.wrap('abcdefghij', 4)")            # list of lines instead of one string
# dedent removes common leading whitespace — essential for triple-quoted
# strings written inside indented code.
def usage() -> str:
    return textwrap.dedent("""\
        usage: monitor [-v] COMMAND
          status   show all hosts
          ping     ping one host
        """)
print(usage())
demo("textwrap.indent('a\\nb', '> ')")

# ===========================================================================
# 5. string.Template for report skeletons
# ===========================================================================
section("5. string.Template for report skeletons")

report = Template("""\
Host report for $host
  disk:   ${disk}%
  uptime: $uptime
""")
print(report.substitute(host="storage-01", disk=91, uptime="41 days"))
note("Template is the right tool when the layout lives in a file a non-",
     "programmer edits: no code can run from inside it (unlike f-strings).")

# ===========================================================================
# 6. difflib: what changed, and 'did you mean'
# ===========================================================================
section("6. difflib: what changed, and 'did you mean'")

before = "port=8080\nhost=storage-01\ndebug=false\n".splitlines(keepends=True)
after = "port=9090\nhost=storage-01\ndebug=false\nretries=3\n".splitlines(keepends=True)
print("".join(difflib.unified_diff(before, after, "old.conf", "new.conf", n=1)))

commands = ["status", "start", "stop", "restart", "logs"]
demo("difflib.get_close_matches('statsu', commands, n=1)")
demo("difflib.get_close_matches('xyz', commands, n=1)")
demo("round(difflib.SequenceMatcher(None, 'app-01', 'ap-01').ratio(), 2)")
note("get_close_matches powers 'unknown command; did you mean ...?' in one line.")

# ===========================================================================
# 7. Recipe: a tiny log-line parser
# ===========================================================================
section("7. Recipe: a tiny log-line parser")

LOG_LINE = re.compile(
    r"(?P<ts>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"\[(?P<level>[A-Z]+)\] "
    r"(?P<source>[\w.-]+): "
    r"(?P<msg>.*)"
)

def parse_line(line: str) -> dict | None:
    m = LOG_LINE.match(line.rstrip("\n"))
    return m.groupdict() if m else None

log_text = """\
2026-12-02 10:15:03 [ERROR] nginx: upstream timed out
2026-12-02 10:15:04 [INFO] monitor: retrying in 5s
garbage line that will be skipped
2026-12-02 10:15:09 [ERROR] nginx: upstream timed out
2026-12-02 10:15:10 [WARN] disk: /dev/sda1 at 91%
"""
records = [r for r in map(parse_line, log_text.splitlines()) if r]
demo("len(records)")
demo("Counter(r['level'] for r in records)")
demo("Counter(r['msg'] for r in records if r['level'] == 'ERROR').most_common(1)")
note("regex -> dicts -> Counter: that pipeline is 80% of all log analysis.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_top_words(text: str, n: int) -> list:
    """
    Return the n most common words as (word, count) tuples, case-insensitive,
    ignoring punctuation (a word is a run of letters/digits).
    ex_top_words('The cat and the hat.', 1) -> [('the', 2)]
    """
    todo()


def ex_parse_config(text: str) -> dict:
    """
    Parse key=value lines into a dict of stripped strings. Skip blank lines
    and lines starting with '#'. Values may contain '='.
    ex_parse_config('# c\\nport = 8080\\nname=storage-01\\n') -> {'port': '8080', 'name': 'storage-01'}
    """
    todo()


def ex_tokenize(expr: str) -> list:
    """
    Split an arithmetic expression into tokens: integers, the operators
    + - * / and parentheses. Whitespace is ignored.
    ex_tokenize('12+ 3*(4-1)') -> ['12', '+', '3', '*', '(', '4', '-', '1', ')']
    Hint: one re.findall with an alternation is enough.
    """
    todo()


def ex_did_you_mean(cmd: str, choices: list) -> str | None:
    """
    Return the closest choice to cmd, or None if nothing is close.
    ex_did_you_mean('statsu', ['status', 'start', 'stop']) -> 'status'
    ex_did_you_mean('xyz', ['status']) -> None
    Hint: difflib.get_close_matches.
    """
    todo()


def ex_level_counts(log_text: str) -> dict:
    """
    Count log levels in text whose lines contain '[LEVEL]'. Lines without a
    bracketed level are ignored. Return a plain dict.
    ex_level_counts('[ERROR] a\\n[INFO] b\\n[ERROR] c\\nnoise') -> {'ERROR': 2, 'INFO': 1}
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("top_words", ex_top_words, [("the", 2)], "The cat and the hat.", 1)
check("top_words: punctuation", ex_top_words, [("up", 3)], "up. Up, UP! down", 1)

check("parse_config", ex_parse_config, {"port": "8080", "name": "storage-01"}, "# c\nport = 8080\nname=storage-01\n")
check("parse_config: value with =", ex_parse_config, {"url": "a=b"}, "\nurl = a=b\n")

check("tokenize", ex_tokenize, ["12", "+", "3", "*", "(", "4", "-", "1", ")"], "12+ 3*(4-1)")
check("tokenize: single number", ex_tokenize, ["42"], " 42 ")

check("did_you_mean", ex_did_you_mean, "status", "statsu", ["status", "start", "stop"])
check("did_you_mean: nothing close", ex_did_you_mean, None, "xyz", ["status"])

check("level_counts", ex_level_counts, {"ERROR": 2, "INFO": 1}, "[ERROR] a\n[INFO] b\n[ERROR] c\nnoise")
check("level_counts: empty", ex_level_counts, {}, "")

summary()
