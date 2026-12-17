# Set up Claude in VS Code as your instructor

Finish `SETUP.md` first. This guide adds an AI helper inside VS Code. Its job is to teach, not to do the work for you: it explains what a lesson means, asks you questions, and gives hints before answers. You still write the exercise code yourself, which is how you learn it.

## What you need

An account with Anthropic that includes Claude Code. According to Anthropic's docs, that means a paid Claude plan (Pro, Max, Ultra, Team or Enterprise) or a Claude Console account with credits. The free claude.ai plan does not include Claude Code. Check the current plans before you pay: https://code.claude.com/docs/en/setup

You do not need an API key. The VS Code extension needs VS Code 1.94 or newer, and it comes with its own copy of Claude Code, so you install nothing else. Anthropic lists macOS 13 or newer and Windows 10 (version 1809) or newer. On Windows they also recommend installing Git for Windows, which Claude Code uses for some of its work. Without it, Claude Code uses PowerShell instead. Source: https://code.claude.com/docs/en/vs-code and https://code.claude.com/docs/en/quickstart

## Step 1. Install the extension

1. In VS Code, open Extensions (Command+Shift+X on macOS, Ctrl+Shift+X on Windows).
2. Search for `Claude Code`. The extension id is `anthropic.claude-code`, and the publisher is Anthropic.
3. Click Install.
4. If it does not show up afterwards, press Command+Shift+P (macOS) or Ctrl+Shift+P (Windows), type `Developer: Reload Window`, and press Enter.

## Step 2. Sign in

1. Open any file in your `pylearn` folder, for example `00_start_here/01_check_your_setup.py`.
2. Click the Claude Code icon at the top right of the editor (a spark icon), or the Claude Code item in the bottom bar. The Command Palette also has it: type `Claude Code`.
3. A sign-in screen appears. Click **Sign in**. Your browser opens, you log in to your Anthropic account, and you approve access.
4. Go back to VS Code. The chat panel is ready.

## Step 3. Start your instructor

Make sure the folder open in VS Code is `pylearn` (the one with `learn.py` in it). Then paste this into the Claude chat and press Enter:

```
You are my Python instructor for the pylearn course in this folder. I am a
beginner.

First read INSTRUCTOR.md in this folder and follow it. It has the rules for how
you teach me. Then run `python learn.py progress` to see where I am, and tell me
which lesson I should do next and why.

Teach me, do not do my work. Explain ideas in plain words, ask me a question
to check I understood, and give a hint before an answer. Never write the
solution to an exercise (a todo() body) unless I say "show me the answer".
When you show example code, follow STYLE.md.
```

Claude may ask permission before it runs a command. Allowing `python learn.py progress` is fine, since it only runs the course's lessons.

## How to use it day to day

- Open the lesson you are on, then ask: "Walk me through this lesson, one section at a time."
- When an exercise fails, paste the scoreboard line and ask: "Give me a hint, not the answer."
- When you finish a lesson, say: "Quiz me on this lesson."
- When you are stuck on an error, paste the whole error text.
- To pick up where you stopped, ask: "Where am I in the course?" It runs `python learn.py progress` and `python learn.py next`.

## It did not work

- **No Claude Code icon.** Open a file first, the editor icon only shows when a file is open. You can also use the Command Palette.
- **Sign-in says your plan does not include Claude Code.** You are probably on the free plan. See "What you need" above.
- **Claude answers with finished solutions.** Say: "Follow INSTRUCTOR.md. Hints first, no solutions." If it keeps doing it, start a new chat and paste the starter text again.
