# commands.py: the mailroom command. The ONLY module that prints.
# Run it with:
#   uv run mailroom subscribers
#   uv run mailroom subscribers --since-days 30 --run-date 2026-11-20
#   uv run mailroom next-send --run-date 2026-11-20
#   uv run mailroom check issues/issue-01.md
#
# `uv run mailroom` calls main() below (see [project.scripts] in pyproject.toml).
#
# sys.argv is the list of words from the command line:
#   sys.argv[0] is the program name -> "mailroom"
#   sys.argv[1] is the command      -> "subscribers", "next-send" or "check"
#   sys.argv[2] is the issue file   -> only for "check"
#
# --run-date is optional. When it is missing we use today's date.
# This module (the command line) is the ONLY place allowed to read today's date;
# the logic in subscribers.py always gets the run date passed in.

import sys
from datetime import date

# Borrow the functions from the other modules of our mailroom package.
# (Their tests live in test_subscribers.py and test_newsletter.py: uv run pytest)
from mailroom.subscribers import SUBSCRIBERS_FILE, Subscriber, count_emails, count_group, read_subscribers
from mailroom.subscribers import count_joined_since, next_send
from mailroom.issue import Issue, read_issue
from mailroom.checks import check_issue

GROUPS: list[str] = ["daily-drinkers", "gift-buyers", "tea-curious"]
USAGE: list[str] = [
    "Usage:",
    "  uv run mailroom subscribers [--since-days N] [--run-date YYYY-MM-DD]",
    "  uv run mailroom next-send [--run-date YYYY-MM-DD]",
    "  uv run mailroom check <issue file>",
]


def option_value(args: list[str], name: str) -> str:
    """Give back the word right after `name` in `args`, or "" if it is not there.

    Example: option_value(["mailroom.py", "next-send", "--run-date", "2026-11-20"],
                          "--run-date") gives "2026-11-20".
    """
    i: int = 0
    while i < len(args):
        # check i + 1 first, so args[i + 1] never raises IndexError
        if args[i] == name and i + 1 < len(args):
            return args[i + 1]
        i += 1
    return ""


def read_run_date(args: list[str]) -> date:
    """The run date from --run-date, or today's date when it is missing.

    This is the only function in the project that reads today's date.
    """
    run_text: str = option_value(args, "--run-date") or date.today().isoformat()
    return date.fromisoformat(run_text)


# ---------- the command ----------


def main() -> None:
    """Run the command typed on the command line (`uv run mailroom ...`)."""
    # Check the length first: if no command was typed, sys.argv[1] would
    # raise IndexError. `and` stops early, so [1] is only read when it exists.
    if len(sys.argv) >= 2 and sys.argv[1] == "subscribers":
        subscribers: list[Subscriber] = read_subscribers(SUBSCRIBERS_FILE)
        since_text: str = option_value(sys.argv, "--since-days")
        if since_text != "":
            days: int = int(since_text)
            run_date: date = read_run_date(sys.argv)
            recent: int = count_joined_since(subscribers, run_date, days)
            print("Joined in the last " + str(days) + " days (up to " + run_date.isoformat() + "): " + str(recent))
        else:
            print("Total: " + str(count_emails(subscribers)))
            for group in GROUPS:
                print(group + ": " + str(count_group(subscribers, group)))
    else:
        if len(sys.argv) >= 2 and sys.argv[1] == "next-send":
            send_day: date = next_send(read_run_date(sys.argv))
            print("Next send: " + send_day.isoformat())
        else:
            # check: needs a file name too, so sys.argv must have 3 words.
            if len(sys.argv) >= 3 and sys.argv[1] == "check":
                issue: Issue = read_issue(sys.argv[2])
                problems: list[str] = check_issue(issue)
                if len(problems) == 0:
                    print("OK")
                    sys.exit(0)  # exit code 0: everything was fine
                for problem in problems:
                    print(problem)
                sys.exit(1)  # exit code 1: the issue has problems
            else:
                for usage_line in USAGE:
                    print(usage_line)


# The front door: also lets `uv run python -m mailroom.commands ...` run it.
if __name__ == "__main__":
    main()
