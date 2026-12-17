# Solutions

## 01_pyproject.py
```python
def ex_unpinned(toml_text):
    return [d for d in tomllib.loads(toml_text)["project"]["dependencies"] if "==" not in d]


def ex_entry_point(toml_text, command):
    module, _, function = tomllib.loads(toml_text)["project"]["scripts"][command].partition(":")
    return module, function


def ex_bump_patch(version):
    major, minor, patch = version.split(".")
    return f"{major}.{minor}.{int(patch) + 1}"
```

## 02_dockerfile.py
```python
def ex_instructions(dockerfile):
    return [line.split()[0] for line in dockerfile.splitlines()
            if line.strip() and not line.strip().startswith("#")]


def ex_runs_as_root(dockerfile):
    users = [line.split()[1] for line in dockerfile.splitlines() if line.startswith("USER ")]
    return not users or users[-1] in ("root", "0")


def ex_cache_friendly(dockerfile):
    lines = dockerfile.strip().splitlines()
    install = next(i for i, line in enumerate(lines) if line.startswith("RUN pip"))
    return install < lines.index("COPY . .")
```

## 03_settings_and_health.py
```python
def ex_missing_settings(env, required):
    return [name for name in required if not env.get(name)]


def ex_parse_env_file(text):
    pairs = (line.split("=", 1) for line in text.splitlines()
             if line.strip() and not line.startswith("#"))
    return {key: value for key, value in pairs}


def ex_safe_url(url):
    from urllib.parse import urlsplit
    password = urlsplit(url).password
    return url.replace(f":{password}@", ":***@") if password else url
```
