# checks.py: read the subscribers file and check what is inside.
# Tests are at the bottom. Run it with:  uv run python checks.py
#
# Each row of the file looks like this (columns counted from 0):
#   first_name,last_name,email,group,joined_on,consent
#        0         1       2     3       4        5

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


# ---------- tests ----------
# The front door: these tests run only when this file is run directly
# (uv run python checks.py), not when another file imports it.

if __name__ == "__main__":
    text: str = read_subscribers(SUBSCRIBERS_FILE)

    # Behavior 1: reading the file gives back a string
    assert type(text) == str, "read_subscribers should return a str"

    # Behavior 2: there are 24 emails in total
    total_emails: int = count_emails(text)
    assert total_emails == 24, "expected 24 emails, got " + str(total_emails)

    # Behavior 3: the daily-drinkers group has 8 rows
    daily_drinkers: int = count_group(text, "daily-drinkers")
    assert daily_drinkers == 8, "expected 8 daily-drinkers, got " + str(daily_drinkers)

    print("All checks passed!")
