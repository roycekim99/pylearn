# Solutions — 17 Metaprogramming

Try each exercise for 15 minutes before reading. Solutions are one
reasonable answer, not the only one.

## 01_introspection.py

```python
def ex_public_methods(obj) -> list[str]:
    return sorted(n for n in dir(obj)
                  if not n.startswith("_") and callable(getattr(obj, n)))


def ex_required_params(fn) -> list[str]:
    P = inspect.Parameter
    return [name for name, p in inspect.signature(fn).parameters.items()
            if p.default is P.empty and p.kind not in (P.VAR_POSITIONAL, P.VAR_KEYWORD)]


def ex_caller_name() -> str:
    return sys._getframe(1).f_code.co_name


def ex_to_dict(obj, *, include_class_attrs: bool = False) -> dict:
    out = dict(vars(obj))
    if include_class_attrs:
        for cls in inspect.getmro(type(obj)):
            for k, v in vars(cls).items():
                if k.startswith("__") or callable(v) or k in out:
                    continue
                out[k] = v
    return out
```

## 02_attribute_access_hooks.py

```python
def ex_make_default_dict_obj(default):
    class Defaulting:
        def __getattr__(self, name):      # only reached on a miss
            return default
    return Defaulting()


def ex_readonly_view(target):
    class View:
        def __getattr__(self, name):
            return getattr(target, name)
        def __setattr__(self, name, value):
            raise AttributeError("read-only view")
        def __delattr__(self, name):
            raise AttributeError("read-only view")
    return View()


def ex_case_insensitive(**fields):
    class CI:
        def __init__(self):
            object.__setattr__(self, "_data", {k.lower(): v for k, v in fields.items()})
        def __getattr__(self, name):
            try:
                return self._data[name.lower()]
            except KeyError:
                raise AttributeError(name) from None
        def __setattr__(self, name, value):
            self._data[name.lower()] = value
    return CI()


def ex_access_counter(target):
    class Counter:
        def __init__(self):
            self.counts = {}            # real attribute: never reaches __getattr__
        def __getattr__(self, name):
            self.counts[name] = self.counts.get(name, 0) + 1
            return getattr(target, name)
    return Counter()
```

## 03_descriptors.py

```python
def ex_make_positive_descriptor():
    class Positive:
        def __set_name__(self, owner, name):
            self.name = name
        def __get__(self, instance, owner):
            if instance is None:
                return self
            return instance.__dict__[self.name]
        def __set__(self, instance, value):
            if value < 0:
                raise ValueError(f"{self.name} must be >= 0")
            instance.__dict__[self.name] = value
    return Positive


def ex_make_readonly_after_set():
    class WriteOnce:
        def __set_name__(self, owner, name):
            self.name = name
        def __get__(self, instance, owner):
            if instance is None:
                return self
            if self.name not in instance.__dict__:
                raise AttributeError(f"{self.name} not set yet")
            return instance.__dict__[self.name]
        def __set__(self, instance, value):
            if self.name in instance.__dict__:
                raise AttributeError(f"{self.name} is write-once")
            instance.__dict__[self.name] = value
    return WriteOnce


def ex_make_logged_method():
    class Logged:
        def __init__(self, fn):
            self.fn = fn
        def __set_name__(self, owner, name):
            self.name = name
        def __get__(self, instance, owner):
            if instance is None:
                return self.fn
            def bound(*args, **kwargs):
                instance.__dict__.setdefault("calls", []).append(self.name)
                return self.fn(instance, *args, **kwargs)
            return bound
    return Logged
```

## 04_class_creation_and_metaclasses.py

```python
def ex_make_class(name: str, **attrs) -> type:
    return type(name, (), {**attrs, "fields": sorted(attrs)})


def ex_plugin_base() -> type:
    class Base:
        registry: dict = {}
        def __init_subclass__(cls, *, kind=None, **kw):
            super().__init_subclass__(**kw)
            Base.registry[kind or cls.__name__.lower()] = cls
    return Base


def ex_singleton_meta() -> type:
    class Singleton(type):
        _instances: dict = {}
        def __call__(cls, *a, **kw):
            if cls not in Singleton._instances:
                Singleton._instances[cls] = super().__call__(*a, **kw)
            return Singleton._instances[cls]
        def reset(cls):
            Singleton._instances.pop(cls, None)
    return Singleton


def ex_require_methods(*names) -> type:
    class Enforce(type):
        def __new__(mcls, name, bases, ns, **kw):
            cls = super().__new__(mcls, name, bases, ns, **kw)
            if bases:  # the root class is exempt
                missing = [n for n in names
                           if not any(n in vars(k) for k in cls.__mro__[:-1])]
                if missing:
                    raise TypeError(f"{name} is missing {missing}")
            return cls
    return Enforce
```

## 05_dynamic_code.py

```python
def ex_names_used(src: str) -> list[str]:
    tree = ast.parse(src)
    return sorted({n.id for n in ast.walk(tree)
                   if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)})


def ex_count_calls(src: str) -> int:
    return sum(isinstance(n, ast.Call) for n in ast.walk(ast.parse(src)))


def ex_double_ints(expr: str) -> str:
    class Doubler(ast.NodeTransformer):
        def visit_Constant(self, node):
            if type(node.value) is int:
                return ast.Constant(node.value * 2)
            return node
    tree = ast.fix_missing_locations(Doubler().visit(ast.parse(expr, mode="eval")))
    return ast.unparse(tree)


def ex_safe_eval_with_funcs(expr: str, funcs: dict, **variables):
    tree = ast.parse(expr, mode="eval")
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if not (isinstance(node.func, ast.Name) and node.func.id in funcs
                    and not node.keywords):
                raise ValueError("disallowed call")
        elif isinstance(node, ast.Name):
            if node.id not in variables and node.id not in funcs:
                raise ValueError(f"unknown name: {node.id}")
        elif isinstance(node, ast.Constant):
            if not isinstance(node.value, (int, float)):
                raise ValueError("disallowed constant")
        elif not isinstance(node, ALLOWED):
            raise ValueError(f"disallowed: {type(node).__name__}")
    return eval(compile(tree, "<safe>", "eval"), {"__builtins__": {}},
                {**variables, **funcs})
```

## 06_import_hooks_and_monkeypatching.py

```python
def ex_import_attr(ref: str):
    mod_name, _, attr = ref.partition(":")
    return getattr(importlib.import_module(mod_name), attr)


def ex_module_from_source(name: str, src: str) -> types.ModuleType:
    mod = types.ModuleType(name)
    exec(src, mod.__dict__)
    return mod


def ex_patched_call(target, name: str, replacement, fn):
    original = getattr(target, name)
    setattr(target, name, replacement)
    try:
        return fn()
    finally:
        setattr(target, name, original)


def ex_string_importer(sources: dict) -> object:
    class Finder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
        def find_spec(self, fullname, path, target=None):
            if fullname in sources:
                return importlib.util.spec_from_loader(fullname, self, origin="<string>")
            return None
        def create_module(self, spec):
            return None
        def exec_module(self, module):
            exec(sources[module.__name__], module.__dict__)
    finder = Finder()
    sys.meta_path.insert(0, finder)
    return finder
```
