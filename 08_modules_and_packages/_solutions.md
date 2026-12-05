# Chapter 08 — worked solutions

Try each exercise for 15 minutes before reading. Solutions are minimal, not
the only correct ones.

## 01_imports.py

```python
def ex_import_by_name(name):
    return importlib.import_module(name)

def ex_is_loaded(name):
    return name in sys.modules

def ex_module_filename(name):
    mod = importlib.import_module(name)
    file = getattr(mod, "__file__", None)
    return Path(file).name if file else None

def ex_star_names(module):
    if hasattr(module, "__all__"):
        return sorted(module.__all__)
    return sorted(n for n in dir(module) if not n.startswith("_"))
```

## 02_main_guard_and_scripts.py

```python
def ex_run_source(source):
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "script.py"
        path.write_text(source)
        out = subprocess.run([sys.executable, str(path)],
                             capture_output=True, text=True)
    return out.stdout.strip()

def ex_import_source(name, source):
    d = tempfile.mkdtemp()
    (Path(d) / f"{name}.py").write_text(source)
    sys.path.insert(0, d)
    importlib.invalidate_caches()
    try:
        return importlib.import_module(name).RESULT
    finally:
        sys.path.remove(d)
        shutil.rmtree(d, ignore_errors=True)

def ex_module_dir(file_attr):
    return str(Path(file_attr).resolve().parent)

def ex_has_python_shebang(text):
    first = text.splitlines()[0] if text else ""
    return first.startswith("#!") and "python" in first
```

## 03_packages.py

```python
def ex_make_package(parent, name, modules):
    pkg = Path(parent) / name
    pkg.mkdir(parents=True, exist_ok=True)
    (pkg / "__init__.py").write_text("")
    for mod, src in modules.items():
        (pkg / f"{mod}.py").write_text(src)
    importlib.invalidate_caches()
    return str(pkg / "__init__.py")

def ex_import_relative(name, package):
    return importlib.import_module(name, package)

def ex_is_package(module):
    return hasattr(module, "__path__")

def ex_public_api(module):
    if hasattr(module, "__all__"):
        missing = [n for n in module.__all__ if not hasattr(module, n)]
        if missing:
            raise ValueError(f"__all__ names undefined: {missing}")
        return list(module.__all__)
    return sorted(n for n in dir(module) if not n.startswith("_"))
```

## 04_venv_pip_pyproject.py

```python
def ex_in_venv():
    return sys.prefix != sys.base_prefix

def ex_parse_requirements(text):
    import re
    result = {}
    for line in text.splitlines():
        line = line.split(" #")[0].strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"([A-Za-z0-9_.-]+)\s*(.*)", line)
        name, spec = m.group(1), m.group(2).strip()
        result[name] = spec or None
    return result

def ex_project_name(pyproject_text):
    return tomllib.loads(pyproject_text).get("project", {}).get("name")

def ex_installed_lower():
    return {d.metadata["Name"].lower() for d in metadata.distributions()}
```

## 05_stdlib_vs_third_party_and_layout.py

```python
def ex_origin(name):
    if name in sys.builtin_module_names:
        return "builtin"
    if name in sys.stdlib_module_names:
        return "stdlib"
    try:
        importlib.import_module(name)
    except ModuleNotFoundError:
        return "missing"
    return "other"

def ex_load_entry_point(spec):
    mod_name, _, attr = spec.partition(":")
    return getattr(importlib.import_module(mod_name), attr)

def ex_fresh_value(mod_name, source):
    (EX_DIR / f"{mod_name}.py").write_text(source)
    importlib.invalidate_caches()
    if mod_name in sys.modules:
        mod = importlib.reload(sys.modules[mod_name])
    else:
        mod = importlib.import_module(mod_name)
    return mod.VALUE
```
