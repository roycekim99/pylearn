# Solutions

## 01_subcommands.py
```python
def ex_positive_int(text):
    value = int(text)
    if value <= 0:
        raise argparse.ArgumentTypeError(f"{value} is not positive")
    return value


def ex_parse_todo(argv):
    parser = argparse.ArgumentParser()
    verbs = parser.add_subparsers(dest="verb", required=True)
    add = verbs.add_parser("add")
    add.add_argument("title")
    add.add_argument("--urgent", action="store_true")
    verbs.add_parser("done").add_argument("id", type=int)
    a = parser.parse_args(argv)
    return ("add", a.title, a.urgent) if a.verb == "add" else ("done", a.id)
```

## 02_streams_and_exit_codes.py
```python
def ex_filter_lines(source, sink, word):
    kept = [line for line in source if word in line]
    sink.writelines(kept)
    return len(kept)


def ex_total(source, out, err):
    total = 0
    for line in source:
        line = line.strip()
        if not line:
            continue
        try:
            total += int(line)
        except ValueError:
            print(f"bad line: {line}", file=err)
            return 1
    print(total, file=out)
    return 0
```

## 03_settings_and_testing.py
```python
def ex_timeout(flag, env):
    return flag if flag is not None else float(env.get("TOOL_TIMEOUT", 10.0))


def ex_greet_main(argv, env):
    parser = argparse.ArgumentParser(prog="greet")
    parser.add_argument("name", nargs="?", default=env.get("GREET_NAME", "friend"))
    parser.add_argument("--shout", action="store_true")
    args = parser.parse_args(argv)
    line = f"hello {args.name}"
    print(line.upper() if args.shout else line)
    return 0
```
