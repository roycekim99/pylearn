"""
labmon 1/6: model and config (dataclasses, enum, tomllib)

The capstone builds `labmon`, a tiny server monitor, in six steps. Each
step file is the COMPLETE program at that point: copy forward, extend.
Diff step N against N+1 and you see exactly what the step added. The
program sits at the top of the file; the walkthrough (sections) and the
exercises for the step come after it.

This step: the data model (Status, Host, CheckSpec, Result, Config), a TOML
config loader that validates loudly, and a plan printer. You know the
syntax already; the comments explain the *design decisions*.
"""

import atexit
import shutil
import tempfile
import tomllib
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from pathlib import Path
from typing import Any
from toolkit import section, note, demo, todo, check, summary, exercises_block

# One scratch directory for the whole lesson, removed when Python exits.
WORK = Path(tempfile.mkdtemp(prefix="labmon-"))
atexit.register(shutil.rmtree, WORK, ignore_errors=True)

# =========================================================================
# labmon: model
# =========================================================================

class Status(StrEnum):
    """Outcome of one check. StrEnum: it goes into SQLite/JSON later as plain 'ok'."""
    OK = "ok"
    WARN = "warn"
    FAIL = "fail"        # the TARGET is unhealthy (port closed, disk full)
    ERROR = "error"      # the CHECK broke (bad config, bug, timeout). Never hide it as FAIL.

    @property
    def rank(self) -> int:
        """Definition order is severity order, so max(key=rank) picks the worst."""
        return list(Status).index(self)

# Why dataclasses: the model is pure data. frozen=True makes instances hashable
# and safe to hand to threads (step 03). slots=True: less memory, and a typo like
# r.staus = ... raises instead of silently creating a new attribute.
@dataclass(frozen=True, slots=True)
class Host:
    name: str
    address: str = "127.0.0.1"
    tags: tuple[str, ...] = ()      # tuple, not list: frozen things should hold frozen things

@dataclass(frozen=True, slots=True)
class CheckSpec:
    """WHAT to check, straight from config. HOW to check it is a class (step 02)."""
    host: str                       # host *name*; resolved via Config.host()
    kind: str                       # "tcp", "file", "disk" ...
    params: dict[str, Any] = field(default_factory=dict)   # frozen is shallow: treat as read-only

    @property
    def label(self) -> str:
        """Stable id like 'tcp(port=22)': shown to humans, and a DB key from step 04 on."""
        return f"{self.kind}({', '.join(f'{k}={v}' for k, v in sorted(self.params.items()))})"

@dataclass(frozen=True, slots=True)
class Result:
    host: str
    check: str                      # a CheckSpec.label
    status: Status
    message: str = ""
    duration_ms: float = 0.0        # filled in by the runner (step 03)
    ran_at: datetime = field(default_factory=lambda: datetime.now(UTC))   # aware, never naive

@dataclass(frozen=True, slots=True)
class Config:
    name: str
    hosts: tuple[Host, ...]
    checks: tuple[CheckSpec, ...]   # flat; "checks of host X" is a query, not a structure

    def host(self, name: str) -> Host:
        return next(h for h in self.hosts if h.name == name)

    def checks_for(self, host: Host) -> list[CheckSpec]:
        return [c for c in self.checks if c.host == host.name]

class LabmonError(Exception):
    """Root of labmon's exception tree: `except LabmonError` catches all of ours."""

class ConfigError(LabmonError):
    """The config file is wrong. The message says where and what."""

KNOWN_KINDS = frozenset({"tcp", "file", "disk"})     # step 02 replaces this with a registry

def load_config(path: Path) -> Config:
    """Parse TOML -> validate -> freeze into dataclasses. Fail loudly, early, once."""
    # tomllib (3.11+) is read-only and returns plain dicts/lists. Good: config is
    # parsed once at startup, then frozen. Nothing downstream touches raw dicts.
    try:
        raw = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ConfigError(f"{path.name}: {exc}") from exc    # our type, their cause kept
    hosts: list[Host] = []
    checks: list[CheckSpec] = []
    for i, h in enumerate(raw.get("hosts", [])):
        where = f"hosts[{i}]"                                # every error names its location
        if not isinstance(h.get("name"), str):
            raise ConfigError(f"{where}: 'name' is required")
        if any(x.name == h["name"] for x in hosts):
            raise ConfigError(f"{where}: duplicate host {h['name']!r}")
        hosts.append(Host(h["name"], h.get("address", "127.0.0.1"), tuple(h.get("tags", ()))))
        for j, c in enumerate(h.get("checks", [])):
            if c.get("kind") not in KNOWN_KINDS:
                raise ConfigError(f"{where}.checks[{j}]: unknown kind {c.get('kind')!r}")
            checks.append(CheckSpec(h["name"], c["kind"], {k: v for k, v in c.items() if k != "kind"}))
    if not hosts:
        raise ConfigError(f"{path.name}: no [[hosts]] defined")
    return Config(raw.get("monitor", {}).get("name", "labmon"), tuple(hosts), tuple(checks))

def print_plan(cfg: Config) -> None:
    print(f"  plan {cfg.name!r}: {len(cfg.hosts)} hosts, {len(cfg.checks)} checks")
    for host in cfg.hosts:
        tags = f"  [{', '.join(host.tags)}]" if host.tags else ""
        print(f"    {host.name:<12} {host.address}{tags}")
        for spec in cfg.checks_for(host):
            print(f"      - {spec.label}")


# =========================================================================
# walkthrough for this step
# =========================================================================
section("1. A config file, loaded into frozen objects")

# Inline tables inside an array keep each check on one line. Readers of the
# config see one host per block; the loader flattens checks into Config.checks.
SAMPLE_TOML = """\
[monitor]
name = "mylab"

[[hosts]]
name = "storage-01"
tags = ["storage", "nfs"]
checks = [
  { kind = "tcp", port = 2049 },
  { kind = "disk", path = "/", warn_pct = 20, fail_pct = 10 },
]

[[hosts]]
name = "app-01"
checks = [
  { kind = "tcp", port = 22 },
  { kind = "file", path = "/run/monitor.pid" },
]
"""
cfg_path = WORK / "labmon.toml"
cfg_path.write_text(SAMPLE_TOML)
cfg = load_config(cfg_path)
print_plan(cfg)
demo("cfg.host('storage-01').tags")
demo("cfg.checks[0]")
demo("cfg.checks[1].label")

# ===========================================================================
# 2. Why frozen + slots
# ===========================================================================
section("2. Why frozen + slots")

storage_01 = cfg.host("storage-01")
demo("setattr(storage_01, 'name', 'storage-02')")      # FrozenInstanceError: nobody mutates the plan mid-run
demo("hasattr(storage_01, '__dict__')")          # slots: no per-instance dict, so no accidental attributes
demo("hash(storage_01) == hash(Host('storage-01', tags=('storage', 'nfs')))")   # frozen => hashable
demo("{storage_01, Host('storage-01', tags=('storage', 'nfs'))}")              # value semantics, like a tuple
note("Mutable state (counters, caches, connections) lives in *services*,",
     "never in model objects. That rule makes threads (step 03) boring.")

# ===========================================================================
# 3. Validation fails loudly, early, with a location
# ===========================================================================
section("3. Validation fails loudly, early, with a location")

(WORK / "dup.toml").write_text('[[hosts]]\nname="a"\n[[hosts]]\nname="a"\n')
(WORK / "kind.toml").write_text('[[hosts]]\nname="a"\nchecks=[{kind="ping"}]\n')
(WORK / "broken.toml").write_text('[[hosts]\nname = "a"\n')
demo("load_config(WORK / 'dup.toml')")
demo("load_config(WORK / 'kind.toml')")
demo("load_config(WORK / 'broken.toml')")
demo("load_config(WORK / 'missing.toml').name")
note("Four different root causes, one exception type for callers to handle.",
     "`raise ... from exc` keeps the original in __cause__ for the log.")

# ===========================================================================
# 4. Status is ordered by severity
# ===========================================================================
section("4. Status is ordered by severity")

demo("[s.rank for s in Status]")
demo("max([Status.OK, Status.FAIL, Status.WARN], key=lambda s: s.rank)")
demo("Status('warn')")                    # round-trips from the string a DB will hold
demo("f'{Status.FAIL}'")                  # StrEnum formats as its value
demo("Result('storage-01', 'tcp(port=22)', Status.OK, 'open').ran_at.tzinfo")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_worst(statuses: list[Status]) -> Status:
    """
    Return the most severe Status in the list using Status.rank.
    ex_worst([Status.OK, Status.WARN, Status.OK]) -> Status.WARN.
    An empty list means nothing went wrong: return Status.OK.
    """
    todo()


def ex_hosts_with_tag(cfg: Config, tag: str) -> list[str]:
    """
    Names of hosts carrying `tag`, in config order.
    ex_hosts_with_tag(cfg, 'storage') -> ['storage-01'];  unknown tag -> [].
    """
    todo()


def ex_load_strict(path: Path) -> Config:
    """
    Like load_config, but ALSO raise ConfigError when a 'tcp' check has no
    'port' or its port is outside 1..65535. Reuse load_config; do not copy it.
    Hint: iterate cfg.checks after loading and inspect spec.params.
    """
    todo()


def ex_to_dict(result: Result) -> dict:
    """
    JSON-ready dict of a Result: status as its string value, ran_at as an
    ISO-8601 string, everything else as-is. Hint: dataclasses.asdict, then
    fix the two fields. E.g. {'host': 'storage-01', ..., 'status': 'ok',
    'ran_at': '2026-01-01T00:00:00+00:00'}.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def raises(exc_type: type[BaseException], fn, *args) -> bool:
    """True when fn(*args) raises exc_type. Other exceptions propagate (so TODO still shows)."""
    try:
        fn(*args)
    except exc_type:
        return True
    return False


check("worst picks FAIL", ex_worst, Status.FAIL, [Status.OK, Status.FAIL, Status.WARN])
check("worst of empty is OK", ex_worst, Status.OK, [])
check("hosts_with_tag storage", ex_hosts_with_tag, ["storage-01"], cfg, "storage")
check("hosts_with_tag unknown", ex_hosts_with_tag, [], cfg, "gpu")

(WORK / "noport.toml").write_text('[[hosts]]\nname="a"\nchecks=[{kind="tcp"}]\n')
(WORK / "bigport.toml").write_text('[[hosts]]\nname="a"\nchecks=[{kind="tcp", port=70000}]\n')
check("strict: missing port", raises, True, ConfigError, ex_load_strict, WORK / "noport.toml")
check("strict: port too big", raises, True, ConfigError, ex_load_strict, WORK / "bigport.toml")
check("strict: good config passes", lambda: ex_load_strict(cfg_path).name, "mylab")

fixed = datetime(2026, 1, 1, tzinfo=UTC)
# Status is a StrEnum, so Status.OK == "ok"; the type() test makes sure you
# really converted it to a plain str (json.dumps would accept either, but a
# round-trip through a non-JSON serializer would not).
check("to_dict", ex_to_dict,
      lambda d: type(d["status"]) is str and d == {
          "host": "storage-01", "check": "tcp(port=22)", "status": "ok", "message": "open",
          "duration_ms": 0.0, "ran_at": "2026-01-01T00:00:00+00:00"},
      Result("storage-01", "tcp(port=22)", Status.OK, "open", ran_at=fixed))

summary()
