# issue.py: read a newsletter issue file (for example issues/issue-01.md).
# The rules an issue must follow are checked in checks.py.

from pathlib import Path


def read_issue(path: str) -> str:
    """Read the whole issue file at `path` and give it back as one piece of text."""
    return Path(path).read_text()
