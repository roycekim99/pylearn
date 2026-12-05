# Solutions — 06 Files & I/O

One reasonable answer per exercise. The check helpers in each lesson create
the temp files for you; your function only receives the path.

## 01_pathlib.py

```python
from pathlib import Path

def ex_change_ext(path, new_ext):
    return str(Path(path).with_suffix("." + new_ext))

def ex_count_py_files(root):
    return sum(1 for p in root.rglob("*.py") if p.is_file())

def ex_largest_file(root):
    files = [p for p in root.iterdir() if p.is_file()]
    return max(files, key=lambda p: p.stat().st_size).name

def ex_ensure_dir(path):
    if path.is_dir():
        return False
    path.mkdir(parents=True, exist_ok=True)
    return True
```

## 02_reading_writing_files.py

```python
def ex_count_lines(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f)

def ex_head(path, n):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if len(out) == n:
                break
            out.append(line.rstrip("\n"))
    return out

def ex_append_line(path, text):
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return ex_count_lines(path)

def ex_copy_binary(src, dst, chunk_size=4096):
    total = 0
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while chunk := fin.read(chunk_size):
            fout.write(chunk)
            total += len(chunk)
    return total
```

## 03_json.py

```python
import json
from datetime import datetime

def ex_pretty(obj):
    return json.dumps(obj, indent=2, sort_keys=True)

def ex_int_keys(text):
    return {int(k): v for k, v in json.loads(text).items()}

def ex_save_load(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def ex_dumps_dates(obj):
    def default(o):
        if isinstance(o, datetime):
            return o.isoformat()
        raise TypeError(f"not serialisable: {type(o).__name__}")
    return json.dumps(obj, default=default)

def ex_safe_loads(text, fallback):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return fallback
```

## 04_csv_and_structured_text.py

```python
import configparser, csv, io, tomllib

def ex_csv_to_dicts(text):
    return list(csv.DictReader(io.StringIO(text)))

def ex_write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def ex_sum_column(path, column):
    with open(path, newline="", encoding="utf-8") as f:
        return sum(float(r[column]) for r in csv.DictReader(f))

def ex_ini_int(text, section, key, default):
    cfg = configparser.ConfigParser()
    cfg.read_string(text)
    return cfg.getint(section, key, fallback=default)

def ex_toml_ports(text):
    servers = tomllib.loads(text).get("servers", {})
    return {name: table["port"] for name, table in servers.items()}
```

## 05_context_managers_and_resources.py

```python
import contextlib, os, shutil, tempfile
from pathlib import Path

def ex_read_or_default(path, default):
    with contextlib.suppress(FileNotFoundError):
        return Path(path).read_text(encoding="utf-8")
    return default

def ex_atomic_write(path, text):
    path = Path(path)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".tmp_")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp_name, path)
    except BaseException:
        os.unlink(tmp_name)
        raise

def ex_dir_size(root):
    return sum(p.stat().st_size for p in Path(root).rglob("*") if p.is_file())

def ex_backup_copy(path):
    path = Path(path)
    bak = path.with_name(path.name + ".bak")
    shutil.copy2(path, bak)
    return bak
```

## 06_stdin_stdout_and_args.py

```python
import io, sys
from contextlib import redirect_stdout

def ex_parse_args(argv):
    opts = {"host": None, "verbose": False, "files": []}
    it = iter(argv)
    for arg in it:
        if arg == "-v":
            opts["verbose"] = True
        elif arg == "--host":
            opts["host"] = next(it, None)
        else:
            opts["files"].append(arg)
    return opts

def ex_count_words(stream):
    return sum(len(line.split()) for line in stream)

def ex_capture(fn):
    buf = io.StringIO()
    with redirect_stdout(buf):
        fn()
    return buf.getvalue()

def ex_warn(msg):
    print(f"warning: {msg}", file=sys.stderr)
```
