# Solutions — 05 Strings & text

Read these only after a real attempt. Each is one reasonable answer, not the
only one.

## 01_string_methods.py

```python
def ex_clean_hostname(raw):
    return raw.strip().removesuffix(".").casefold()

def ex_split_kv(line):
    key, sep, value = line.partition("=")
    if not sep:
        return (line.strip(), None)
    return (key.strip(), value.strip())

def ex_snake_to_title(name):
    return " ".join(part.capitalize() for part in name.split("_"))

def ex_pad_ids(ids, width):
    return [str(i).zfill(width) for i in ids]

def ex_split_suffix(filename):
    base, sep, ext = filename.rpartition(".")
    return (base, ext) if sep else (filename, "")
```

Note on `ex_split_suffix`: when the separator is missing, `rpartition` returns
`('', '', filename)` — the whole string lands in the *last* slot, which is why
you must test `sep`.

## 02_formatting.py

```python
def ex_money(amount):
    return f"${amount:,.2f}"

def ex_table_row(name, value, width=12):
    return f"{name:<{width}}|{value:>8.1f}"

def ex_percent(part, whole):
    if whole == 0:
        return "n/a"
    return f"{part / whole:.1%}"

def ex_hex_id(n):
    return f"{n:#06x}"

def ex_stamp(when, label):
    return f"{when:%Y-%m-%d_%H%M}_{label}.log"
```

## 03_regex.py

```python
import re

def ex_extract_ips(text):
    return re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text)

LOG = re.compile(r"(?P<ts>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
                 r"\[(?P<level>\w+)\] (?P<source>\w+): (?P<msg>.*)")

def ex_parse_log_line(line):
    m = LOG.fullmatch(line)
    return m.groupdict() if m else None

def ex_mask_long_digits(s):
    return re.sub(r"\d{4,}", lambda m: "#" * len(m.group()), s)

def ex_camel_to_snake(name):
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name).lower()
```

## 04_unicode_and_bytes.py

```python
import unicodedata

def ex_utf8_size(s):
    return len(s.encode("utf-8"))

def ex_safe_decode(data):
    return data.decode("utf-8", errors="replace")

def ex_same_text(a, b):
    norm = lambda s: unicodedata.normalize("NFC", s).casefold()
    return norm(a) == norm(b)

def ex_hexdump_line(data):
    return data.hex(" ")          # or: " ".join(f"{b:02x}" for b in data)

def ex_strip_accents(s):
    decomposed = unicodedata.normalize("NFD", s)
    return "".join(c for c in decomposed if unicodedata.category(c) != "Mn")
```

## 05_text_processing_recipes.py

```python
import difflib, re
from collections import Counter

def ex_top_words(text, n):
    return Counter(re.findall(r"[a-z0-9]+", text.casefold())).most_common(n)

def ex_parse_config(text):
    out = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, _, value = line.partition("=")
        out[key.strip()] = value.strip()
    return out

def ex_tokenize(expr):
    return re.findall(r"\d+|[-+*/()]", expr)

def ex_did_you_mean(cmd, choices):
    hits = difflib.get_close_matches(cmd, choices, n=1)
    return hits[0] if hits else None

def ex_level_counts(log_text):
    return dict(Counter(re.findall(r"^\[([A-Z]+)\]", log_text, re.MULTILINE)))
```
