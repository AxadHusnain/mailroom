# mailroom.py: the mailroom command.
# Run it with:  uv run mailroom.py subscribers
#
# sys.argv is the list of words from the command line:
#   sys.argv[0] is the file name   -> "mailroom.py"
#   sys.argv[1] is the command     -> "subscribers"

import sys
from pathlib import Path

SUBSCRIBERS_FILE: str = "data/subscribers.csv"
GROUPS: list[str] = ["daily-drinkers", "gift-buyers", "tea-curious"]


# ---------- functions ----------
# (Copied from checks.py for now. Sharing code between our own files
#  needs `import` of our own modules, which we have not learned yet.)


def count_emails(text: str) -> int:
    """Count how many subscriber emails are in the file text (header not counted)."""
    count: int = 0
    for line in text.splitlines():
        email: str = line.split(",")[2]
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


# ---------- the command ----------

# Check the length first: if no command was typed, sys.argv[1] would
# raise IndexError. `and` stops early, so [1] is only read when it exists.
if len(sys.argv) >= 2 and sys.argv[1] == "subscribers":
    text: str = Path(SUBSCRIBERS_FILE).read_text()
    print("Total: " + str(count_emails(text)))
    for group in GROUPS:
        print(group + ": " + str(count_group(text, group)))
else:
    print("Usage: uv run mailroom.py subscribers")
