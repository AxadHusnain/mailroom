# subscribers.py: read the subscribers file and answer questions about it,
# including its dates (who joined lately, the next send day).
# The tests for these functions are in test_subscribers.py (uv run pytest).
#
# Each row of the file looks like this (columns counted from 0):
#   first_name,last_name,email,group,joined_on,consent
#        0         1       2     3       4        5

from datetime import date, timedelta
from pathlib import Path

SUBSCRIBERS_FILE: str = "data/subscribers.csv"


# ---------- functions ----------


def read_subscribers(path: str) -> str:
    """Read the whole file at `path` and give it back as one piece of text."""
    return Path(path).read_text()


def count_emails(text: str) -> int:
    """Count how many subscriber emails are in the file text (header not counted)."""
    count: int = 0
    for line in text.splitlines():
        email: str = line.split(",")[2]
        # skip the header row (its column is named "email") and empty emails
        if email != "email" and email != "":
            count += 1
    return count


def count_group(text: str, group: str) -> int:
    """Count how many subscriber rows belong to `group`, e.g. "daily-drinkers"."""
    count: int = 0
    for line in text.splitlines():
        row_group: str = line.split(",")[3]
        if row_group == group:
            count += 1
    return count


def count_joined_since(text: str, run_date: date, days: int) -> int:
    """Count subscribers who joined in the `days` days up to `run_date`.

    The run date is passed in (never read from the clock here), so the
    answer is the same every time for the same inputs.
    """
    cutoff: date = run_date - timedelta(days=days)
    count: int = 0
    for line in text.splitlines():
        joined_text: str = line.split(",")[4]
        # skip the header row (its column is named "joined_on")
        if joined_text != "joined_on":
            joined: date = date.fromisoformat(joined_text)
            # inside the window: on or after the cutoff, and not after the run date
            if joined >= cutoff and joined <= run_date:
                count += 1
    return count


def next_send(run_date: date) -> date:
    """The next send day: the first Monday of the month after `run_date`."""
    # Step 1: the 1st of next month (December rolls over to January next year)
    if run_date.month == 12:
        first: date = date(run_date.year + 1, 1, 1)
    else:
        first: date = date(run_date.year, run_date.month + 1, 1)

    # Step 2: walk forward one day at a time until it is a Monday (0)
    day: date = first
    while day.weekday() != 0:
        day = day + timedelta(days=1)
    return day
