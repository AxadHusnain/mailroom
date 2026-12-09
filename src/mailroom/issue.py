# issue.py: a newsletter issue (for example issues/issue-01.md) as an Issue object.
# The rules an issue must follow are checked in checks.py.
# The tests for this module are in test_issue.py (uv run pytest).
#
# An issue file looks like this (lines counted from 0):
#   0  Subject: The Steep Club opens Monday
#   1  Preview: Your monthly tea box, ...
#   2+ the body: greeting, text, one link, sign-off, footer

from pathlib import Path


class Issue:
    """One newsletter issue, split into its parts.

    subject and preview hold only their text ("Subject:" cut off).
    They are None when the line is missing, and "" when it is empty.
    """

    def __init__(self, subject: str | None, preview: str | None, body: str, links: list[str]) -> None:
        self.subject: str | None = subject
        self.preview: str | None = preview
        self.body: str = body
        self.links: list[str] = links

    def personalize(self, first_name: str) -> Issue:
        """Give back a NEW Issue with first_name where {{first_name}} was.

        This issue is not changed, so it can be personalized again for the
        next subscriber. Other placeholders, like {{unsubscribe_url}}, stay.
        """
        # subject and preview may be None, and None has no .replace
        subject: str | None = self.subject
        if subject is not None:
            subject = subject.replace("{{first_name}}", first_name)
        preview: str | None = self.preview
        if preview is not None:
            preview = preview.replace("{{first_name}}", first_name)
        body: str = self.body.replace("{{first_name}}", first_name)
        return Issue(subject, preview, body, self.links)


def find_links(text: str) -> list[str]:
    """The web addresses of every [text](http...) link in `text`, in order.

    Example: "[Join](https://a.example/x)" gives ["https://a.example/x"].
    """
    links: list[str] = []
    for line in text.splitlines():
        # "[Join](https://a.example/x)".split("](") -> ["[Join", "https://a.example/x)"]
        # Every piece after the first starts with a link's address.
        pieces: list[str] = line.split("](")
        i: int = 1
        while i < len(pieces):
            # the address ends at the first ")"
            address: str = pieces[i].split(")")[0]
            if address.startswith("http"):
                links = links + [address]
            i += 1
    return links


def issue_from_text(text: str) -> Issue:
    """Split the text of an issue into an Issue."""
    lines: list[str] = text.splitlines()

    # Line 0 must be the Subject line; check the length first (no IndexError).
    subject: str | None = None
    if len(lines) >= 1 and lines[0].startswith("Subject:"):
        subject = lines[0].removeprefix("Subject:").strip()

    # Line 1 must be the Preview line.
    preview: str | None = None
    if len(lines) >= 2 and lines[1].startswith("Preview:"):
        preview = lines[1].removeprefix("Preview:").strip()

    # The body starts after the Subject and Preview lines that were found.
    start: int = 0
    if subject is not None:
        start = 1
    if preview is not None:
        start = 2
    body: str = ""
    i: int = start
    while i < len(lines):
        body += lines[i] + "\n"
        i += 1

    return Issue(subject, preview, body, find_links(body))


def read_issue(path: str) -> Issue:
    """Read the issue file at `path` and give it back as an Issue."""
    return issue_from_text(Path(path).read_text())
