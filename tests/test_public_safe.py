"""Fails if a tracked file contains a home-network detail or an unfilled placeholder.

Run from the course folder:  python3 tests/test_public_safe.py

Budget: 1 subprocess (git ls-files), under 10 seconds (a cold disk is slow).
"""
import re
import subprocess
import time
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
# Each string is written in two halves so this file does not match itself.
BANNED = ["10." "47.", "/mnt/" "vault", "/home/" "royce", "DOWNLOAD-" "LOCATION-TBD",
          "gmail" ".com"]
# Old machine names, as whole words in any case: a numbered one or one right after a
# written "\n" count, a longer word that only contains the letters does not.
NAMES = ["jet" "son", "h" "p2", "n" "as", "ras" "pi", "p" "ve"]
OLD_NAME = re.compile(r"(?:(?<![a-z])|(?<=\\n)|(?<=\\t))(?:%s)(?![a-z])" % "|".join(NAMES), re.I)
MAX_SECONDS, MAX_SUBPROCESSES = 10.0, 1


def find(text):
    found = [s for s in BANNED if s.lower() in text.lower()]
    return found + sorted(set(OLD_NAME.findall(text)))


def test_no_private_strings():
    t0 = time.perf_counter()
    with mock.patch.object(subprocess, "Popen", wraps=subprocess.Popen) as popen:
        names = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True,
                               capture_output=True, text=True).stdout.split("\0")
    hits = []
    for name in filter(None, names):
        text = (ROOT / name).read_text(encoding="utf-8", errors="replace")
        hits += [f"{name}: {s}" for s in find(name + "\n" + text)]
    secs = time.perf_counter() - t0
    print(f"public-safe scan: {len(list(filter(None, names)))} files, {secs:.2f}s (budget {MAX_SECONDS}s), "
          f"subprocesses {popen.call_count} (budget {MAX_SUBPROCESSES})")
    assert not hits, "\n".join(hits)
    assert popen.call_count <= MAX_SUBPROCESSES, f"{popen.call_count} subprocesses started"
    assert secs < MAX_SECONDS, f"{secs:.2f}s over budget"


def test_name_matching():
    for n in NAMES:
        for text in (n, n.upper(), f"my-{n}.local", f"{n}2", "a\\n" + n):
            assert find(text), text
    assert not find("nasty dynasty pvexyz")


if __name__ == "__main__":
    for fn in (test_no_private_strings, test_name_matching):
        fn()
        print("ok", fn.__name__)
