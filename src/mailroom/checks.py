# checks.py: check a newsletter issue against docs/email-rules.md.
# Every check takes an Issue (see issue.py), never the raw text.
# The tests for these functions are in test_newsletter.py (uv run pytest).

from mailroom.issue import Issue


def check_subject(issue: Issue) -> list[str]:
    """Check the Subject line. Give back a list of problems (empty when fine)."""
    # None means the issue does not START with a Subject line.
    if issue.subject is None:
        return ["subject is missing"]
    # issue_from_text already cut off "Subject:" and the spaces around it.
    if issue.subject == "":
        return ["subject is empty"]
    if len(issue.subject) > 50:
        return ["subject is too long"]
    return []


def check_preview(issue: Issue) -> list[str]:
    """Check the Preview line (line 2). Same steps as check_subject."""
    if issue.preview is None:
        return ["preview is missing"]
    if issue.preview == "":
        return ["preview is empty"]
    if len(issue.preview) > 90:
        return ["preview is too long"]
    return []


def check_greeting(issue: Issue) -> list[str]:
    """The reader must be greeted with {{first_name}} in the body."""
    # `in` is True when the small text is found anywhere in the big text.
    if "{{first_name}}" in issue.body:
        return []
    return ["greeting is missing"]


def check_link(issue: Issue) -> list[str]:
    """Exactly one link (issue_from_text found them all, http and https)."""
    if len(issue.links) == 0:
        return ["link is missing"]
    if len(issue.links) > 1:
        return ["too many links"]
    return []


def check_footer(issue: Issue) -> list[str]:
    """Both footer lines must be there, as the last two lines of the issue."""
    lines: list[str] = issue.body.splitlines()
    has_because: bool = False
    has_unsubscribe: bool = False
    for line in lines:
        if line.startswith("You're getting this because"):
            has_because = True
        if "Unsubscribe: {{unsubscribe_url}}" in line:
            has_unsubscribe = True
    # Step 1: one message if either footer line is missing anywhere.
    if not (has_because and has_unsubscribe):
        return ["footer is missing"]
    # Step 2: both are there, so now they must be the LAST two lines.
    # Check the length first, so lines[-2] never raises IndexError.
    if (
        len(lines) >= 2
        and lines[-2].startswith("You're getting this because")
        and "Unsubscribe: {{unsubscribe_url}}" in lines[-1]
    ):
        return []
    return ["footer is not last"]


def check_issue(issue: Issue) -> list[str]:
    """Check every rule, in the order of docs/email-rules.md.

    Each check gives back a list; + joins them into one list of all problems.
    """
    return (
        check_subject(issue)
        + check_preview(issue)
        + check_greeting(issue)
        + check_link(issue)
        + check_footer(issue)
    )
