# subscribers.py: read the subscribers file and answer questions about it,
# including its dates (who joined lately, the next send day).
# The tests for these functions are in test_subscribers.py (uv run pytest).
#
# Each row of the file looks like this (columns counted from 0):
#   first_name,last_name,email,group,joined_on,consent
#        0         1       2     3       4        5

from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

SUBSCRIBERS_FILE: str = "data/subscribers.csv"


@dataclass
class Subscriber:
    """One row of the subscribers file, one field per column."""

    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: date  # turned from text into a date once, when the file is read
    consent: str


# ---------- functions ----------


def read_subscribers(path: str) -> list[Subscriber]:
    """Read the file at `path` and give back one Subscriber per row.

    A bad date in the file raises ValueError here, while reading.
    """
    subscribers: list[Subscriber] = []
    lines: list[str] = Path(path).read_text().splitlines()
    # Start at 1: line 0 is the header row.
    i: int = 1
    while i < len(lines):
        row: list[str] = lines[i].split(",")
        subscriber: Subscriber = Subscriber(
            row[0], row[1], row[2], row[3], date.fromisoformat(row[4]), row[5]
        )
        subscribers = subscribers + [subscriber]
        i += 1
    return subscribers


def count_emails(subscribers: list[Subscriber]) -> int:
    """Count how many subscribers have an email (empty emails not counted)."""
    count: int = 0
    for subscriber in subscribers:
        if subscriber.email != "":
            count += 1
    return count


def count_group(subscribers: list[Subscriber], group: str) -> int:
    """Count how many subscribers belong to `group`, e.g. "daily-drinkers"."""
    count: int = 0
    for subscriber in subscribers:
        if subscriber.group == group:
            count += 1
    return count


def count_joined_since(subscribers: list[Subscriber], run_date: date, days: int) -> int:
    """Count subscribers who joined in the `days` days up to `run_date`.

    The run date is passed in (never read from the clock here), so the
    answer is the same every time for the same inputs.
    """
    cutoff: date = run_date - timedelta(days=days)
    count: int = 0
    for subscriber in subscribers:
        # inside the window: on or after the cutoff, and not after the run date
        if subscriber.joined_on >= cutoff and subscriber.joined_on <= run_date:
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
