# Packaging with Docker

A customer cannot run "it works on my machine". You ship a package that
installs with one command, or a container image that already holds Python,
your code and its dependencies.

Goals:
- describe a project in `pyproject.toml`, with a command it installs
- write a Dockerfile that builds quickly and does not run as root
- take settings from the environment and report that the service is healthy

Read in order: `01_pyproject.py`, `02_dockerfile.py`, `03_settings_and_health.py`.
Chapter 08 lesson 4 introduces venv, pip and pyproject.

Feeds: all three FDE capstones, roadmap goals 10, 11 and 12.

No installs needed. The lessons read and check the files as text and never
start a build. If Docker is installed, lesson 2 prints the commands to try
yourself. Without it the lesson says so.
