"""
The __main__ guard: one file, library and script

The same .py file can be imported by other code AND run from the command
line. The trick is that Python names the file you *run* `__main__`, while an
imported copy gets its real module name. This lesson covers the guard, the
difference between `python file.py` and `python -m module`, the `main()`
convention, `__file__`, and the shebang line. You should know lesson 01 of
this chapter. In real code every CLI tool and most test-friendly scripts rely
on this pattern, including learn.py in this repo.
"""

import importlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

PY = sys.executable                 # the interpreter running THIS lesson


def run(*args, **kwargs):
    """subprocess.run, but flush our own stdout first. When stdout is a pipe
    (learn.py captures it) Python buffers prints, and a child process would
    otherwise write its lines BEFORE ours appear. Classic ordering gotcha."""
    sys.stdout.flush()
    return subprocess.run(list(args), **kwargs)

# ===========================================================================
# 1. __name__ depends on how the file was started
# ===========================================================================
section("1. __name__ depends on how the file was started")

# The script you launch is christened "__main__". Anything it imports keeps
# its filename-derived name. Same file, two identities.
demo("__name__")
demo("sys.argv[0].rsplit('/', 1)[-1]")  # the script path, as given

tmp = Path(tempfile.mkdtemp(prefix="pylearn_main_"))
greeter_py = tmp / "greeter.py"   # NOT called `greeter`: the import below would shadow it
greeter_py.write_text(
    '"""greeter — says hello. Importable AND runnable."""\n'
    "import sys\n"
    "\n"
    "def greet(name):\n"
    "    return f'hello, {name}'\n"
    "\n"
    "print(f'    [greeter body] __name__ = {__name__!r}')\n"
    "\n"
    "if __name__ == '__main__':\n"
    "    # Only reached when run directly, never on import.\n"
    "    who = sys.argv[1] if len(sys.argv) > 1 else 'world'\n"
    "    print('    [greeter main]', greet(who))\n"
)
sys.path.insert(0, str(tmp))
importlib.invalidate_caches()

print("-- importing greeter:")
import greeter                      # body prints its __name__, main block skipped
demo("greeter.greet('storage-01')")

print("-- running greeter as a script (python greeter.py gateway-01):")
# subprocess.run launches a brand-new interpreter, exactly like your shell would.
run(PY, str(greeter_py), "gateway-01")

# ===========================================================================
# 2. python -m module  vs  python path/to/file.py
# ===========================================================================
section("2. python -m module  vs  python path/to/file.py")

# `python -m name` asks the IMPORT SYSTEM to find `name` (via sys.path), then
# runs it as __main__. Differences from `python file.py`:
#   * sys.path[0] is the CURRENT DIRECTORY, not the file's directory
#   * it works for modules inside packages: python -m pkg.tool
#   * relative imports inside the module work (they don't for a bare file)
print("-- python -m greeter  (cwd = temp dir):")
run(PY, "-m", "greeter", "app-01", cwd=tmp)

# Lots of the stdlib is runnable this way. json.tool pretty-prints JSON:
out = run(PY, "-m", "json.tool", input='{"up": true, "load": 0.4}',
                     capture_output=True, text=True)
print(out.stdout, end="")
note("Others worth knowing: python -m venv, -m pip, -m http.server, -m timeit,",
     "-m unittest, -m pdb script.py, -m zipfile, -m calendar.")

# Even under -m, __name__ is '__main__'. The ORIGINAL name survives in
# __spec__.name — handy for logging which module is actually running.
probe = tmp / "probe.py"
probe.write_text("print('    __name__ =', __name__, '| __spec__.name =', __spec__.name if __spec__ else None)\n")
print("-- python probe.py:");  run(PY, str(probe))
print("-- python -m probe:");  run(PY, "-m", "probe", cwd=tmp)

# ===========================================================================
# 3. The main() convention
# ===========================================================================
section("3. The main() convention")

# Put the script logic in a function. Benefits: testable (call main([...])
# from a test), no stray globals, and a clean exit code via sys.exit.
#
#     def main(argv: list[str] | None = None) -> int:
#         args = sys.argv[1:] if argv is None else argv
#         ...
#         return 0            # 0 = success, anything else = failure
#
#     if __name__ == "__main__":
#         sys.exit(main())
#
tool = tmp / "tool.py"
tool.write_text(
    "import sys\n"
    "def main(argv=None):\n"
    "    args = sys.argv[1:] if argv is None else argv\n"
    "    if not args:\n"
    "        print('usage: tool HOST', file=sys.stderr)\n"
    "        return 2\n"
    "    print('    pinging', args[0])\n"
    "    return 0\n"
    "if __name__ == '__main__':\n"
    "    sys.exit(main())\n"
)
demo("run(PY, str(tool), 'storage-01').returncode")
demo("run(PY, str(tool), stderr=subprocess.DEVNULL).returncode")
importlib.invalidate_caches()
import tool                         # import: nothing runs, but main() is callable
demo("tool.main(['build-01'])")
note("sys.exit(int) sets the process exit status your shell sees in $?.",
     "sys.exit('message') prints the message to stderr and exits with 1.")

# ===========================================================================
# 4. __file__ — where am I?
# ===========================================================================
section("4. __file__ — where am I?")

# Every module loaded from disk gets __file__. The idiom for "the folder
# this file lives in" (used by learn.py to find chapters) is:
demo("Path(__file__).name")
demo("Path(__file__).resolve().parent.name")
demo("greeter.__file__ == str(greeter_py)")
# Not every module has one: builtins live inside the interpreter, and in
# the REPL `__file__` is simply undefined.
demo("sys.__file__")
note("Build data paths from __file__, never from the current directory:",
     "the cwd is wherever the USER ran you from, not where your code is.")

# ===========================================================================
# 5. The shebang
# ===========================================================================
section("5. The shebang")

# The first line of learn.py is a *shebang*. On Unix, if the file is marked
# executable (chmod +x learn.py) you can run `./learn.py` and the kernel
# hands it to the program named on that line. `/usr/bin/env python3` means
# "whichever python3 is first on PATH" — portable across machines.
learn_py = Path(__file__).resolve().parent.parent / "learn.py"
demo("learn_py.read_text().splitlines()[0]")
demo("os.access(learn_py, os.X_OK)")      # executable bit set?
note("Python itself ignores the shebang (it is a comment). It only matters",
     "to the shell. Windows uses the `py` launcher to read it instead.")

for name in ("greeter", "tool"):
    sys.modules.pop(name, None)
sys.path.remove(str(tmp))
shutil.rmtree(tmp)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_run_source(source: str) -> str:
    """
    Write `source` to a temporary .py file, run it with the current
    interpreter (sys.executable) as a SCRIPT in a child process, and return
    everything it printed to stdout with surrounding whitespace stripped.
    ex_run_source("print('hi')") -> "hi".
    Clean up the temp file afterwards. Hint: tempfile.TemporaryDirectory,
    subprocess.run(..., capture_output=True, text=True).
    """
    todo()


def ex_import_source(name: str, source: str):
    """
    Write `source` to <tempdir>/<name>.py, make it importable, import it with
    importlib.import_module and return the value of its module-level
    attribute RESULT. Importing must NOT trigger the module's main guard.
    ex_import_source("m1", "RESULT = 7") -> 7.
    Hint: sys.path.insert(0, dir); importlib.invalidate_caches().
    """
    todo()


def ex_module_dir(file_attr: str) -> str:
    """
    Given a module's __file__ value, return the ABSOLUTE path of the
    directory that contains it, as a string, with symlinks resolved.
    ex_module_dir("/tmp/x/../x/tool.py") -> "/private/tmp/x" on macOS
    (the exact prefix depends on the OS; the check compares with pathlib).
    """
    todo()


def ex_has_python_shebang(text: str) -> bool:
    """
    Return True if the FIRST line of `text` is a shebang that mentions
    python, e.g. "#!/usr/bin/env python3" or "#!/usr/bin/python".
    "" -> False; "# not a shebang\\n#!/usr/bin/env python3" -> False.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("run_source prints", ex_run_source, "hi",
      "print('hi')")
check("run_source guard runs as script", ex_run_source, "main ran",
      "if __name__ == '__main__':\n    print('main ran')")
check("import_source RESULT", ex_import_source, 7,
      "pylearn_ex_m1", "RESULT = 7")
check("import_source guard skipped", ex_import_source, "quiet",
      "pylearn_ex_m2",
      "RESULT = 'quiet'\nif __name__ == '__main__':\n    RESULT = 'ran as script'")
check("module_dir", ex_module_dir, str(Path(__file__).resolve().parent), __file__)
check("shebang env", ex_has_python_shebang, True, "#!/usr/bin/env python3\nprint(1)")
check("shebang not first line", ex_has_python_shebang, False, "# x\n#!/usr/bin/env python3")
check("shebang empty", ex_has_python_shebang, False, "")

summary()
