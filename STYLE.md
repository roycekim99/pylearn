# pylearn lesson authoring rules

Every lesson file in this repo follows the same shape so a learner always
knows where to look. Chapter `01_basics` is the reference implementation.

## Layout

```
NN_chapter_name/
    README.md          # what the chapter teaches, order to read, 3-5 bullet goals
    01_topic.py        # lesson 1  (runnable: PYTHONPATH=. python NN_x/01_topic.py)
    02_topic.py        # lesson 2 ...
    _solutions.md      # OPTIONAL: hints/solutions, deliberately not .py so it
                       # isn't picked up by the runner and isn't tempting to import
```

Chapter folders: `NN_snake_case`. Lesson files: `NN_snake_case.py`. Two digits.

## A lesson file, top to bottom

1. **Module docstring.** First line = the title shown by `learn.py` (≤ 60 chars).
   Then 3–8 lines: what this lesson covers, what the reader should already know,
   and one sentence on *why it matters in real code*.
2. `from toolkit import section, note, demo, todo, check, summary, exercises_block`
   (import only what is used; `summary` is always used if there are exercises).
3. **Teaching part**, split into `section("...")` blocks. Rules:
   - Explain in comments *right above* the code they describe. The learner reads
     the source first, then runs it. Comments carry the teaching; prints show proof.
   - Use `demo("expr")` to show expression → value. Use `note(...)` for one-line
     prose that should appear in the output. Use plain `print` for anything else.
   - Show the *wrong* or *surprising* thing too, not only the right thing
     (mutable default args, `is` vs `==`, float 0.1+0.2, late-binding closures…).
   - Every section should be something the learner can tweak and re-run.
   - Mention the idiomatic name for things ("this is called *unpacking*").
4. **Exercises** at the bottom, guarded by `if __name__ == "__main__":` is NOT
   used for exercises; instead the whole file runs top to bottom and ends with:

   ```python
   exercises_block()

   def ex_reverse_words(s: str) -> str:
       """Return the words of s in reverse order: 'a b c' -> 'c b a'."""
       todo()

   check("reverse_words", ex_reverse_words, "c b a", "a b c")
   summary()
   ```

   - 2–5 exercises per lesson, each a function starting with `ex_`, with a
     docstring that fully specifies the task and gives one example.
   - Body is `todo()` so the scoreboard shows TODO until solved.
   - Each exercise has ≥1 `check(...)`. Include an edge case where sensible.
   - Difficulty ramps within the lesson. The last one may need a web search or
     the docs — say so in the docstring ("hint: look up str.partition").
5. End with `summary()`.

## Voice

- Second person, direct, no fluff. "You" not "we".
- Short paragraphs in comments (≤ 4 lines). Blank comment line between ideas.
- Prefer concrete, slightly fun data (hostnames, playlists, sensor readings)
  over `foo`/`bar`.
- When a feature has a Python version requirement (match 3.10, `type` 3.12,
  t-strings 3.14) say so in a comment.
- Never leave a lesson that crashes before reaching `summary()`. Surprising
  behaviour should be *shown*, not allowed to abort the run. Use `demo()` for
  expressions that raise — it catches and prints the exception.

## Size

- 80–220 lines per lesson. If longer, split the lesson.
- 3–6 lessons per chapter.

## Verification before you call a chapter done

```
PYTHONPATH=. python NN_chapter/01_x.py      # each lesson runs clean, ends with scoreboard
python learn.py NN                          # titles render (docstring first lines OK)
```

A lesson is "clean" when: exit code 0, no traceback except ones intentionally
printed by `demo()`, and the last lines are the `exercises: 0/N passing` box.
