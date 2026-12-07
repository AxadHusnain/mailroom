# mailroom.py: the mailroom command.
# Run it with:  uv run mailroom.py subscribers
#
# sys.argv is the list of words from the command line:
#   sys.argv[0] is the file name   -> "mailroom.py"
#   sys.argv[1] is the command     -> "subscribers"

import sys

# Borrow the functions from our own file checks.py (no ".py" in the name).
# checks.py keeps its tests behind the front door, so they do not run here.
from checks import SUBSCRIBERS_FILE, count_emails, count_group, read_subscribers

GROUPS: list[str] = ["daily-drinkers", "gift-buyers", "tea-curious"]


# ---------- the command ----------
# The front door: the command runs only when this file is run directly
# (uv run mailroom.py subscribers), not when another file imports it.

if __name__ == "__main__":
    # Check the length first: if no command was typed, sys.argv[1] would
    # raise IndexError. `and` stops early, so [1] is only read when it exists.
    if len(sys.argv) >= 2 and sys.argv[1] == "subscribers":
        text: str = read_subscribers(SUBSCRIBERS_FILE)
        print("Total: " + str(count_emails(text)))
        for group in GROUPS:
            print(group + ": " + str(count_group(text, group)))
    else:
        print("Usage: uv run mailroom.py subscribers")
