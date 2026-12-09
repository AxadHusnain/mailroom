# Agents.md — read this before touching the project

This file tells any AI agent (Claude Code, Codex, etc.) everything it needs to
know about **mailroom**. Keep it up to date as the learner progresses.

## What this project is

- **mailroom** is a *learning* project. The learner is working through
  Panaversity's Agent Factory book, **Chapter 13: Programming Fundamentals in
  the AI Era** — https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/
- The goal is to **learn programming fundamentals by building this project**,
  not to ship the fastest or most clever code.
- What mailroom will actually do (sorting/handling "mail" items) will be
  decided together with the learner, lesson by lesson.

## Language and tools

| Thing | Choice |
|---|---|
| Language | **Python** (the course shows TypeScript too; this project uses Python only) |
| Python version | **3.15** (latest stable, managed by `uv`, pinned in `.python-version`) |
| Package/project manager | **uv** |
| Runner | `uv run mailroom <command>` (calls `main()` in `src/mailroom/commands.py`) |
| Type checker | **Pyright, strict mode** — `uv run pyright` (config in `pyproject.toml`) |
| Tests | **pytest** — `uv run pytest` (dev dependency); one `test_...` function per behavior, plain `assert` with a message |
| Linter | None yet (ruff comes in Lab 13) |
| Version control | Git + GitHub |

Layout: one package, `src/mailroom/`, with **one module per job**:

| Module | Its job |
|---|---|
| `subscribers.py` | `Subscriber`, the subscribers file and its dates (`read_subscribers`, `count_joined_since`, `next_send`) |
| `issue.py` | `Issue`, reading a newsletter issue file (`read_issue`, `personalize`) |
| `checks.py` | checking an issue against `docs/email-rules.md` |
| `commands.py` | the command line (`uv run mailroom ...`) |

The tests (`test_*.py`), `data/`, `issues/` and `docs/` stay at the top
level. Modules import each other as `from mailroom.<module> import ...`.

- **One module per job.** New code goes in the module whose job it is; a new
  job gets a new module (and a line in the table above).
- **Only the commands module prints.** `subscribers.py`, `issue.py` and
  `checks.py` return values; `commands.py` turns them into output.
- **Pass `Subscriber` and `Issue` objects around, never raw rows or raw
  text.** Only `read_subscribers` and `issue_from_text` / `read_issue` touch
  the raw file text; every other function takes a `list[Subscriber]` or an
  `Issue`.

## Progress: concepts covered (up to lesson 13.9)

Only use these. Code an agent writes must stay inside this list.

- **13.1 You read, the agent writes** — values, strings, lists `[...]`,
  variables with `=`, positions counted from 0 (`items[0]`), `print(...)`.
- **13.2 The workbench** — runner, tests, type checker, linter; `uv run python`,
  `uv run pyright`; type labels like `cents: int`; strict type checking;
  Git basics (`status`, `diff`, `log --oneline`, `add`, `commit -m`,
  `switch -c`, `tag`).
- **13.3 Values, types and variables** — `str`, `int`, `float` (never for
  money), `bool`, `None`; comments `#`; `+` joins text / adds numbers;
  `int(...)` conversion (raises `ValueError`); `TypeError` for number + text;
  **money is always whole cents (`int`)**.
- **13.4 Decisions and repetition** — `if` / `else`, `==`, `>`, `>=`, `<`,
  `<=`, indentation as blocks, `for` loops over a list, filtering with an `if`
  inside a loop, list comprehensions `[x for x in xs if ...]`.
- **13.5 Two conditions, empty values, while** — `and` / `or` / `not`;
  comparing ISO date text with `<=`; empty values (`""`, `None`, `0`) are
  falsy; fallback with `or`; `while` loops; `+=`.
- **13.6 Functions** — `def`, typed parameters, return types (`-> int`),
  `return`, arguments vs parameters, pure/deterministic functions, the
  signature as a contract, `assert` with a message to check results.
- **13.7 Lists and dictionaries** — indexing, `len`, `sorted()` with
  `key=` (including `lambda`) and `reverse=True`, `.sort()` changes in place;
  `dict[str, str]`, `d["key"]`, `KeyError`, `.get(key, default)`,
  `IndexError`; a dictionary as a record (`inv["status"]`).
- **13.8 Reading files** — `from pathlib import Path`; `Path("data/x.csv").read_text()` gives the whole file
  as one `str`; `.splitlines()` turns text into a list of lines;
  `.split(",")` cuts a CSV line into columns; skipping the header row;
  `...` as a placeholder body for a function not written yet;
  `type(x) == str` to check a value's type; tests-first: write the asserts,
  see them fail (red), implement, see them pass (green). Practice file:
  `subscribers.py` (reads `data/subscribers.csv`; first written as `checks.py`).
- **Extra (taught between lessons): command-line arguments** — `import sys`
  (whole-module import, used as `sys.something`); `sys.argv` is a
  `list[str]` of the command's words, where `sys.argv[0]` is the file name and
  `sys.argv[1]` is the first word typed after it; check
  `len(sys.argv) >= 2 and ...` before reading `[1]` (`and` stops early, so no
  `IndexError`). Used in `mailroom.py`: `uv run mailroom.py subscribers`
  prints the total and each group's count.
- **Extra (taught between lessons): the front door** — every file has a
  hidden `__name__`: it is `"__main__"` when the file is run directly, and the
  file's own name (e.g. `"front_door"`) when another file imports it. Code
  under `if __name__ == "__main__":` runs only through the front door; code
  outside it runs either way. `mailroom.py` (command) keeps its top-level code
  behind the front door. (The old `checks.py` did too, before its checks
  became pytest tests.)
- **Extra (taught between lessons): importing our own files** — a `.py` file
  in the same folder can be imported by its name without `.py`:
  `import tools` → `tools.double(3)`, or `from tools import double` →
  `double(3)`. The import runs the whole file once, top to bottom, at the
  `import` line (front-door code is skipped); a second import of the same file
  does not run it again. `mailroom.py` does
  `from subscribers import SUBSCRIBERS_FILE, count_emails, count_group, read_subscribers`.
- **13.9 Dates** — `from datetime import date, timedelta`;
  `date.fromisoformat("2026-11-20")` turns ISO text into a `date` (bad text
  raises `ValueError`); `.isoformat()` turns it back into text;
  `date(year, month, day)` (month 13 raises `ValueError`); `.year`, `.month`;
  `timedelta(days=n)` added to / subtracted from a date (month lengths are
  handled for you); comparing dates with `<`, `<=`, `>=`, `==`;
  `.weekday()` (Monday is `0`, Sunday is `6`); stepping forward with a
  `while` loop until a weekday matches; `date.today()` reads the clock, so it
  is **not pure** — only the command line may call it. In `subscribers.py`:
  `count_joined_since(text, run_date, days)` and `next_send(run_date)`
  (first Monday of the next month). In `mailroom.py`: `option_value(args, name)`
  and `read_run_date(args)`.
- **Extra (taught early, ahead of 13.11): pytest** — the checks are now
  **tests**. `uv add --dev pytest` adds it; `uv run pytest` finds files named
  `test_*.py` and runs every function named `test_...` in them. Each test
  checks **one behavior** and is named for it (e.g.
  `test_next_send_rolls_over_to_january`); test functions return nothing, so
  they are typed `-> None`. A false `assert` fails only that test; the others
  still run. No front door or "All checks passed!" print is needed.
  `checks.py` was split in two: the functions moved unchanged to
  `subscribers.py`, and its six checks became the six tests in
  `test_subscribers.py`. A test file is named after the file it tests.
- **Extra (taught between lessons): three string tools** —
  `.startswith(x)` is `True` if the text begins with `x`;
  `.removeprefix(x)` gives back the text with `x` cut off the front;
  `.strip()` gives back the text without spaces at both ends (so a text of
  only spaces becomes `""`). Used in `newsletter.py`:
  `check_subject(issue_text)` returns a `list[str]` of problems (empty when
  the subject is fine), tested in `test_newsletter.py`.
- **Extra (taught between lessons): negative positions** — a list can be
  counted from the back: `items[-1]` is the last item, `items[-2]` the one
  before it, whatever the list's length (`days[0] == days[-4]` for a 4-item
  list). Going past the start (`days[-5]` on 4 items) raises `IndexError`, so
  check `len(items) >= 2` before reading `items[-2]`. Used in
  `newsletter.py`: `check_footer` checks that the footer is the last two
  lines (`"footer is not last"` otherwise).

- **Extra (taught between lessons): a package** — a folder of `.py` files
  with an `__init__.py` in it is a *package*; each file in it is a *module*.
  Ours is `src/mailroom/`, so its modules are imported with the package name
  in front: `from mailroom.checks import check_issue`. `pyproject.toml` has
  `[project.scripts] mailroom = "mailroom.commands:main"`, so
  `uv run mailroom subscribers` calls `main()` in `commands.py` (the old
  front-door code now lives in `main()`). `main.py` was deleted.

- **Extra (taught between lessons): classes and dataclasses** — `class Box:`
  makes a new type. `__init__(self, ...) -> None` runs when you call
  `Box(...)` and stores values on the object (`self.tea = tea`); `self` is
  "this particular object". A `def` inside a class is a *method*, called with
  a dot: `mine.label()`. `from dataclasses import dataclass` and the
  decorator line `@dataclass` above a class of typed fields
  (`name: str`, `price_cents: int`) make Python write `__init__` (and a
  readable print, `Tea(name='Sencha', price_cents=1250)`) for you; pyright
  then catches a wrong type, e.g. `Tea("Sencha", "12.50")`. (`@dataclass` is
  the only decorator covered.) `.replace(old, new)` gives back the text with
  every `old` changed to `new`; other text, like `{{unsubscribe_url}}`, is
  left as it is. The type label `str | None` means "a `str` or `None`";
  check it with `if x is None:`, after which pyright knows `x` is a `str`.
  Used in `issue.py`: `Issue` is a `@dataclass` (subject, preview, body,
  links) with a `personalize(first_name)` method, built by
  `issue_from_text(text)` / `read_issue(path)`. In `subscribers.py`:
  `Subscriber` is a `@dataclass` with one field per column (`joined_on` is a
  `date`), and `read_subscribers(path)` gives back a `list[Subscriber]`.

### Not covered yet — do NOT use without teaching first

Reading errors/tracebacks in
depth and `try`/`except` (13.10), the TDG loop and pytest features beyond plain
`test_` functions with `assert` (13.11), and anything
beyond the chapter: inheritance and other class features beyond the
ones above, f-strings, `with`, exceptions we raise ourselves, decorators
other than `@dataclass`, generators, async, third-party libraries.

> **Rule:** if a task needs a concept that is not in the covered list, the
> agent must **stop and teach it first** (short explanation + tiny example,
> using PRIMM-AI+ below), get the learner's go-ahead, and then add it to the
> covered list in this file.

## How we work: PRIMM-AI+

The course's method. Every new piece of code goes through these steps:

1. **Predict** — the learner says what the code will do *before* it runs.
   The agent stays quiet and does not give the answer.
2. **Run** — run it (with the learner's permission) and look at the real output.
3. **Investigate** — compare the prediction with the output and ask *why*.
   The agent explains a line when asked.
4. **Modify** — change one thing, predict again, run again. The agent makes
   the edit the learner describes.
5. **Make** — the learner specifies their own version; the agent builds it;
   the learner verifies it with a run or a test.

Operating rule: **predict before you run, every time. A run or a test
decides** — never accept an answer (especially math) just because an agent
said it.

## Rules for agents

- Ask before acting; show the code and explain it in plain words.
- Keep code at the learner's current level (see the covered list). Prefer
  clear and simple over short and clever.
- Every function has type labels on parameters and return value; the project
  must pass `uv run pyright` (strict) with 0 errors.
- Check function results with `assert` and a message.
- **The learner decides the test cases and their expected answers.** Never
  change an expected answer to make a test pass. If an answer looks wrong,
  stop and tell the learner; they decide.
- Money in whole cents (`int`), never `float`.
- **Never read today's date inside the logic. Pass the run date in.**
  Functions take a `run_date: date` parameter; only the command line
  (`commands.py`, `read_run_date`) may call `date.today()`, and only as the
  fallback when `--run-date` is not given. This keeps the logic pure and the
  checks the same every day.
- **When something breaks, show the full error first.** Paste the complete
  error (the whole traceback), exactly as printed, before changing any code
  or data. Then explain it and propose a fix, and wait for the learner's
  go-ahead.
- Small commits with clear messages; push to GitHub when a step works.
- After each lesson, update **Progress** above.

## Commands

```
uv run pytest             # run all tests (add -v to see each test's name)
uv run mailroom subscribers   # print total + each group
uv run mailroom subscribers --since-days 30 [--run-date 2026-11-20]
uv run mailroom next-send [--run-date 2026-11-20]   # first Monday of next month
uv run mailroom check issues/issue-01.md   # OK, or one problem per line
uv run pyright             # type check (strict)
git status / git diff      # see changes
```
