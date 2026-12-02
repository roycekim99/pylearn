# Modules & packages

Every Python file is a module; every folder with modules is a package. This
chapter shows what `import` really does (find, run once, cache), how to make a
file that is both a library and a script, how packages and relative imports
fit together, and how the packaging world (venv, pip, pyproject.toml) hangs
off those same mechanics. Several lessons build throwaway modules in a temp
directory at runtime so you can watch the import system react.

You should already be comfortable with functions (04), files/pathlib (06) and
exceptions (07).

Goals:
- explain `sys.modules`, `sys.path` and why a module's top level runs only once
- write `if __name__ == "__main__":` correctly and know when `python -m` differs
- build a package with `__init__.py`, relative imports and `__all__`
- create and detect a virtual environment; read a minimal `pyproject.toml`
- find where any module lives on disk and choose a sane project layout

Read in order: `01_imports.py`, `02_main_guard_and_scripts.py`, `03_packages.py`,
`04_venv_pip_pyproject.py`, `05_stdlib_vs_third_party_and_layout.py`.
Stuck? `_solutions.md` has worked answers.
