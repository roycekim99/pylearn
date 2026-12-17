"""
Regular expressions with the re module

Regex is a tiny language for describing text patterns. This lesson covers
the six functions you need (search/match/fullmatch/findall/finditer/sub,
plus split), raw strings, groups and named groups, flags, compile(),
greedy vs lazy quantifiers, and ready-made patterns for IPs, hostnames and
log lines. It ends with when NOT to use regex. You should be comfortable
with string methods (previous lesson).

Why it matters: every log scraper, validator and bulk rename you write is
a regex waiting to happen — and a regex you misread is a silent bug.
"""

import re

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Raw strings: always write patterns as r'...'
# ===========================================================================
section("1. Raw strings: always write patterns as r'...'")

# Backslashes mean something to Python AND to regex. In a normal string
# '\n' is already a newline before regex sees it. An r-string hands the
# backslashes through untouched, which is what regex wants.
demo("len('\\n'), len(r'\\n')")        # 1 vs 2 characters
demo("r'\\d+' == '\\\\d+'")            # the same pattern, written two ways
note("Rule: every regex pattern is an r-string. No exceptions, no thinking.")

# ===========================================================================
# 2. search, match, fullmatch — and the Match object
# ===========================================================================
section("2. search, match, fullmatch — and the Match object")

line = "storage01: disk 91% used, inode 12% used"
demo("re.search(r'\\d+%', line)")        # first hit anywhere -> Match object
demo("re.match(r'\\d+%', line)")         # anchored at position 0 -> None here
demo("re.match(r'\\w+:', line)")         # match = 'does the string START with'
demo("re.fullmatch(r'\\d+', '2049')")    # the WHOLE string must match
demo("re.fullmatch(r'\\d+', '2049a')")

m = re.search(r"(\d+)%", line)
demo("m.group()")                # whole match
demo("m.group(1)")               # first capture group
demo("m.span()")                 # (start, end) indexes into line
demo("line[m.start():m.end()]")
demo("bool(m)")                  # Match objects are truthy; None is falsy
# The #1 regex crash: calling .group() on None when nothing matched.
demo("re.search(r'nvme', line).group()")
note("Always `if m := re.search(...):` (walrus, 3.8+) before using m.")

# ===========================================================================
# 3. findall vs finditer
# ===========================================================================
section("3. findall vs finditer")

demo("re.findall(r'\\d+%', line)")             # list of strings
demo("re.findall(r'(\\w+) (\\d+)%', line)")     # with groups: list of TUPLES of groups
demo("re.findall(r'(\\d+)%', line)")            # one group: list of that group only
note("findall changes shape depending on how many groups you have.",
     "finditer always yields Match objects — predictable, and lazy.")
for m in re.finditer(r"(\w+) (\d+)%", line):
    print(f"    {m.group(1):<6} {m.group(2):>3}%  at {m.span()}")

# ===========================================================================
# 4. Groups, named groups, alternation, character classes
# ===========================================================================
section("4. Groups, named groups, alternation, character classes")

log = "2026-12-02 10:15:03 [ERROR] nginx: upstream timed out"
pat = r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>[\d:]+) \[(?P<level>\w+)\] (?P<src>\w+): (?P<msg>.*)"
m = re.match(pat, log)
demo("m.group('level')")
demo("m.groupdict()")
demo("m['src']")                 # Match supports [] indexing by name or number
demo("m.groups()[:2]")           # all groups as a tuple

# Quick reference, in comments so you can look back here:
#   .      any char except newline        \d \w \s   digit, word char, whitespace
#   [abc]  one of these   [^abc] not      \D \W \S   the opposites
#   a|b    alternation                    ^ $        start / end (of string or line)
#   ?  *  +  {n}  {n,m}                   quantifiers: 0-1, 0+, 1+, exactly, range
#   (...)  capture   (?:...) non-capture  (?P<name>...) named capture
#   \b     word boundary                  \.  \[ \(   escaped literals
demo("re.findall(r'\\b(?:storage-01|gateway-01|app-01)\\b', 'storage-01 gateway-012 app-01 storage-01x')")
demo("re.findall(r'[A-Z][a-z]+', 'App Server on the Office LAN')")
demo("re.search(r'(\\w)\\1', 'bookkeeper').group()")   # \1 backreference: a doubled letter

# ===========================================================================
# 5. sub and split
# ===========================================================================
section("5. sub and split")

demo("re.sub(r'\\d', '#', 'card 4242 pin 1234')")
demo("re.sub(r'\\d', '#', 'card 4242 pin 1234', count=4)")
demo("re.sub(r'(\\w+)@(\\w+)', r'\\2 at \\1', 'admin@storage01')")          # \1 in the replacement
demo("re.sub(r'(?P<u>\\w+)@(?P<h>\\w+)', r'\\g<h>:\\g<u>', 'admin@storage01')")  # named: \g<name>
# A FUNCTION as the replacement gets the Match and returns the text:
demo("re.sub(r'\\d+', lambda m: str(int(m.group()) * 2), 'load 3 of 8')")
demo("re.split(r'[,;]\\s*', 'storage-01, gateway-01;app-01,  build-01')")   # split on a pattern
demo("re.split(r'(\\d+)', 'eth0 wlan1')")                  # capture group -> separators kept

# ===========================================================================
# 6. Flags and compile()
# ===========================================================================
section("6. Flags and compile()")

demo("re.findall(r'error', 'Error ERROR error', re.IGNORECASE)")
text = "first line\nsecond line\nthird"
demo("re.findall(r'^\\w+', text)")               # ^ matches only the string start
demo("re.findall(r'^\\w+', text, re.MULTILINE)") # with M: every line start
demo("re.search(r'line.second', text)")          # . does not cross newlines
demo("re.search(r'line.second', text, re.DOTALL).group()")

# re.VERBOSE lets you write a readable pattern with whitespace and comments.
IPV4 = re.compile(r"""
    \b
    (?:\d{1,3}\.){3}    # three groups of 1-3 digits followed by a dot
    \d{1,3}             # the last group
    \b
""", re.VERBOSE)
demo("IPV4.findall('storage-01=10.20.1.5 pi=10.20.1.3 bad=999.1.1.1')")
note("Note the catch: \\d{1,3} happily matches 999. Validate ranges in Python",
     "(int(part) <= 255) instead of growing the regex to 100 characters.")
note("compile() once at module level when you reuse a pattern; re caches",
     "recent patterns anyway, so the win is readability plus .findall/.sub methods.")

# ===========================================================================
# 7. Greedy vs lazy quantifiers
# ===========================================================================
section("7. Greedy vs lazy quantifiers")

html = "<b>storage-01</b> and <b>gateway-01</b>"
demo("re.findall(r'<b>.*</b>', html)")     # greedy: .* grabs as much as possible
demo("re.findall(r'<b>.*?</b>', html)")    # lazy ?: as little as possible
demo("re.findall(r'<b>[^<]*</b>', html)")  # often better: 'anything but <'
note("Greedy is the default for * + ? {}. Add ? to make them lazy.",
     "Lazy still scans forward char by char; a negated class is faster and clearer.")

# ===========================================================================
# 8. Patterns you will actually reuse
# ===========================================================================
section("8. Patterns you will actually reuse")

HOSTNAME = re.compile(r"^(?!-)[a-z0-9-]{1,63}(?<!-)(\.(?!-)[a-z0-9-]{1,63}(?<!-))*$", re.I)
demo("bool(HOSTNAME.match('app-01.local'))")
demo("bool(HOSTNAME.match('-bad.local'))")      # (?!-) lookahead: must not start with -
KV = re.compile(r"(\w+)=(\"[^\"]*\"|\S+)")      # key=value or key="quoted value"
demo("KV.findall('user=admin msg=\"disk full\" level=warn')")
DURATION = re.compile(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?")
demo("DURATION.fullmatch('1h30m').groups()")     # optional groups -> None when absent

# ===========================================================================
# 9. When NOT to use regex
# ===========================================================================
section("9. When NOT to use regex")

note("- A fixed string: `'ERROR' in line`, line.startswith(), .split(',').",
     "- Nested structures (HTML, JSON, parentheses): use a real parser.",
     "- Anything you cannot explain in one comment line — split it into steps.",
     "- Patterns with nested quantifiers like (a+)+ can take exponential time",
     "  on crafted input (catastrophic backtracking). Keep quantifiers simple.")
demo("'ERROR' in log")           # same question as re.search(r'ERROR', log), no regex

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_extract_ips(text: str) -> list:
    """
    Return every IPv4-looking address in text, in order of appearance.
    ex_extract_ips('storage-01 10.20.1.5, pi 10.20.1.3') -> ['10.20.1.5', '10.20.1.3']
    No addresses -> []. Do not worry about octets above 255.
    """
    todo()


def ex_parse_log_line(line: str) -> dict | None:
    """
    Parse 'YYYY-MM-DD HH:MM:SS [LEVEL] source: message' into a dict with
    keys ts, level, source, msg. Return None if the line does not fit.
    ex_parse_log_line('2026-12-02 10:15:03 [ERROR] nginx: upstream timed out')
      -> {'ts': '2026-12-02 10:15:03', 'level': 'ERROR', 'source': 'nginx',
          'msg': 'upstream timed out'}
    Hint: named groups + groupdict().
    """
    todo()


def ex_mask_long_digits(s: str) -> str:
    """
    Replace every run of 4 OR MORE digits with the same number of '#'.
    Shorter runs stay. ex_mask_long_digits('card 1234567 pin 12') -> 'card ####### pin 12'
    Hint: re.sub with a function replacement.
    """
    todo()


def ex_camel_to_snake(name: str) -> str:
    """
    Convert simple camelCase to snake_case: 'diskUsagePct' -> 'disk_usage_pct'.
    Already-snake input is returned unchanged. Hint: re.sub with a pattern
    that captures a lowercase letter followed by an uppercase one, then
    .lower() the result.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("extract_ips", ex_extract_ips, ["10.20.1.5", "10.20.1.3"], "storage-01 10.20.1.5, pi 10.20.1.3")
check("extract_ips: none", ex_extract_ips, [], "no addresses here, 1.2 is not one")

check("parse_log_line", ex_parse_log_line,
      {"ts": "2026-12-02 10:15:03", "level": "ERROR", "source": "nginx", "msg": "upstream timed out"},
      "2026-12-02 10:15:03 [ERROR] nginx: upstream timed out")
check("parse_log_line: garbage", ex_parse_log_line, None, "not a log line")

check("mask_long_digits", ex_mask_long_digits, "card ####### pin 12", "card 1234567 pin 12")
check("mask_long_digits: exactly four", ex_mask_long_digits, "####", "1234")

check("camel_to_snake", ex_camel_to_snake, "disk_usage_pct", "diskUsagePct")
check("camel_to_snake: already snake", ex_camel_to_snake, "disk_usage", "disk_usage")

summary()
