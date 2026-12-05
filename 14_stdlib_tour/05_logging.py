"""
logging: print() that grew up

print() can't be turned off, has no timestamp, no severity, and goes to one
place. The logging module fixes all of that with a few lines of setup. This
lesson covers basicConfig, levels, format strings, per-module loggers,
handlers (to a temp file), exception info, and lazy %-formatting. You should
know functions, modules and `with` (Chapters 04, 06, 08).
Why it matters: every long-running script eventually needs "what happened at
03:14 last night?", and logging is how you answer that.
"""

import logging
import sys
import tempfile
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why not print()?
# ===========================================================================
section("1. Why not print()?")

note("print() cannot be: switched off per module, filtered by severity,",
     "timestamped for free, or sent to a file AND the terminal at once.",
     "logging does all of that with one call to basicConfig().")

# ===========================================================================
# 2. basicConfig, levels and format
# ===========================================================================
section("2. basicConfig, levels and format")

# basicConfig configures the ROOT logger once; later calls are ignored unless
# force=True. The format string uses %-style names from the LogRecord.
logging.basicConfig(
    stream=sys.stdout,                  # default is stderr; stdout keeps lesson output in order
    level=logging.INFO,                 # show INFO and above; DEBUG is dropped
    format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("lesson")       # a named logger; the root is getLogger()

# The five standard levels, lowest to highest. Each is also an int.
demo("logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR, logging.CRITICAL")
log.debug("you will NOT see this — below the INFO threshold")
log.info("storage-01 backup started")
log.warning("disk %d%% full", 91)       # %% for a literal % when args are given
log.error("rsync exited 23")
log.critical("disk unreachable")
demo("log.isEnabledFor(logging.DEBUG)")
demo("logging.getLevelName(30)")
demo("log.getEffectiveLevel()")         # inherited from root: 20

# ===========================================================================
# 3. One logger per module: getLogger(__name__)
# ===========================================================================
section("3. One logger per module: getLogger(__name__)")

# Logger names form a dotted tree. 'app.net' is a child of 'app', which is a
# child of the root. Children inherit levels and hand records up to parents
# (propagation), so configuring the root configures everything.
app = logging.getLogger("app")
net = logging.getLogger("app.net")
demo("net.parent is app")
demo("logging.getLogger('app.net') is net")   # same name -> same object (a registry)
app.setLevel(logging.WARNING)           # quiet a whole subtree at once
net.info("handshake ok")                # dropped: effective level is WARNING
net.warning("retrying 10.20.1.5")
demo("net.getEffectiveLevel()")
app.setLevel(logging.NOTSET)            # back to inheriting
note("In a real module write: log = logging.getLogger(__name__) at the top.",
     "Libraries log; only the application configures handlers.")

# ===========================================================================
# 4. Handlers: the same record to a file
# ===========================================================================
section("4. Handlers: the same record to a file")

# A logger can have many handlers; each can have its own level and format.
tmpdir = tempfile.TemporaryDirectory()
logfile = Path(tmpdir.name) / "monitor.log"
fh = logging.FileHandler(logfile, encoding="utf-8")
fh.setLevel(logging.WARNING)            # only warnings+ reach the file
fh.setFormatter(logging.Formatter("%(levelname)s|%(name)s|%(message)s"))
log.addHandler(fh)
log.info("this reaches stdout only")
log.warning("this reaches stdout AND the file")
fh.flush()
demo("logfile.read_text().strip()")
log.removeHandler(fh)
fh.close()
tmpdir.cleanup()                        # temp dir and file are gone
demo("logfile.exists()")
note("Other handlers: RotatingFileHandler, TimedRotatingFileHandler,",
     "SysLogHandler, SMTPHandler, QueueHandler (for threads), NullHandler.")

# ===========================================================================
# 5. Logging exceptions
# ===========================================================================
section("5. Logging exceptions")

# Inside an except block, log.exception() = log.error(..., exc_info=True):
# the traceback is appended to the record. Never log just str(exc).
try:
    {"storage-01": 1}["gateway-01"]
except KeyError:
    log.exception("lookup failed")      # see the traceback lines below
try:
    1 / 0
except ZeroDivisionError:
    log.warning("division trouble", exc_info=True)   # any level can carry exc_info
note("Those tracebacks were PRINTED BY LOGGING on purpose; the lesson didn't crash.")

# ===========================================================================
# 6. Lazy %-formatting of arguments
# ===========================================================================
section("6. Lazy %-formatting of arguments")

# Pass arguments separately: logging formats them ONLY if the record is emitted.
# With an f-string, the formatting work happens even when the level is off.
class Expensive:
    calls = 0
    def __str__(self):
        Expensive.calls += 1
        return "<report>"

big = Expensive()
log.debug("report: %s", big)            # dropped -> __str__ never called
demo("Expensive.calls")
log.debug(f"report: {big}")             # f-string evaluated BEFORE the call
demo("Expensive.calls")
log.info("host=%s port=%d load=%.2f", "storage-01", 22, 0.4567)
note("Bonus: with %-args, tools like Sentry group identical messages together.",
     "For big apps, configure everything from a dict: logging.config.dictConfig({...}).")

logging.getLogger().handlers.clear()   # tidy up so the exercises start neutral

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_level_name(level: int) -> str:
    """
    Return the name logging uses for a numeric level.
    ex_level_name(20) -> 'INFO'; ex_level_name(25) -> 'Level 25'
    """
    todo()


def ex_make_logger(name: str, level: int) -> logging.Logger:
    """
    Return the logger called `name` with its level set to `level` and
    propagation to parent loggers switched OFF.
    ex_make_logger("pylearn.x", logging.DEBUG).level -> 10
    """
    todo()


def ex_log_to_string(messages: list) -> str:
    """
    Create a fresh logger (any unique name, e.g. f'ex{id(messages)}', so
    repeated calls don't pile handlers onto one logger; level INFO, propagate False) with
    a StreamHandler writing to an io.StringIO using format
    '%(levelname)s:%(message)s'. Emit each (level_name, text) pair via
    logger.log(...), then return the captured text.
    ex_log_to_string([("info", "boot ok"), ("error", "disk full")]) -> 'INFO:boot ok\\nERROR:disk full\\n'
    ex_log_to_string([("debug", "x")]) -> ''      (DEBUG is below INFO)
    """
    todo()


def ex_log_exception(fn) -> str:
    """
    Call fn(). If it raises, log it with the traceback attached (using the
    same StringIO-handler technique) and return the captured text; if it
    doesn't raise, return ''. The returned text must contain the exception
    type name and the word 'Traceback'.
    ex_log_exception(lambda: 1 / 0) -> '...Traceback...ZeroDivisionError...'
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("level_name INFO", ex_level_name, "INFO", 20)
check("level_name custom", ex_level_name, "Level 25", 25)
check("make_logger", lambda: (lambda l: (l.name, l.level, l.propagate))(ex_make_logger("pylearn.x", logging.DEBUG)),
      ("pylearn.x", 10, False))
check("log_to_string", ex_log_to_string, "INFO:boot ok\nERROR:disk full\n", [("info", "boot ok"), ("error", "disk full")])
check("log_to_string drops debug", ex_log_to_string, "", [("debug", "x")])
check("log_exception captures", ex_log_exception,
      lambda out: "Traceback" in out and "ZeroDivisionError" in out, lambda: 1 / 0)
check("log_exception silent on success", ex_log_exception, "", lambda: 42)

summary()
