# Redis

Redis is a server that keeps small values in memory, under string keys, and
answers very quickly. Services use it for caches, rate limits and job queues.
The lessons run against a small fake written in Python, so you can read
exactly what each command does.

Goals:
- cache a slow answer with an expiry time
- count requests to enforce a rate limit
- pass jobs from one program to another through a list

Read in order: `01_keys_and_expiry.py`, `02_caching_and_rate_limits.py`,
`03_queues.py`.

Feeds: FDE roadmap goals 11 (LLM gateway) and 12 (agent orchestration).

No installs needed. `fake_redis.py` uses the same method names as the real
`redis` package. To run the last section of lesson 3 against a real server:

    python3 -m pip install redis
    export PYLEARN_REDIS_URL=redis://localhost:6379/0

It writes one key named `pylearn:demo` that expires after ten seconds.
Without the package or the variable that section says it was skipped.
