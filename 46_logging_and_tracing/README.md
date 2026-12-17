# Logging and OpenTelemetry

When a service misbehaves at a customer, logs and traces are what you have to
work from. A log line says that something happened. A trace shows one request
from start to finish and where its time went.

Goals:
- write logs as JSON lines that a machine can search
- tie every line of one request together with an id
- record spans with OpenTelemetry and read them back

Read in order: `01_structured_logs.py`, `02_request_context.py`,
`03_tracing.py`. Chapter 14 lesson 5 covers the basics of `logging`.

Feeds: all three FDE capstones, roadmap goals 10, 11 and 12.

Lessons 1 and 2 need no installs. Lesson 3 uses OpenTelemetry:

    python3 -m pip install opentelemetry-sdk

Without it the lesson runs and says which checks were skipped. Spans are kept
in memory, so nothing is sent anywhere.
