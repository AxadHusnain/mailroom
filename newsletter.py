# newsletter.py: check a newsletter issue against docs/email-rules.md.
# The tests for these functions are in test_newsletter.py (uv run pytest).


def check_subject(issue_text: str) -> list[str]:
    """Check the Subject line. Give back a list of problems (empty when fine)."""
    lines: list[str] = issue_text.splitlines()
    # The rules say an issue must START with the Subject line.
    if len(lines) == 0 or not lines[0].startswith("Subject:"):
        return ["subject is missing"]
    # Cut off "Subject:" and the spaces around the text that is left.
    subject: str = lines[0].removeprefix("Subject:").strip()
    if subject == "":
        return ["subject is empty"]
    if len(subject) > 50:
        return ["subject is too long"]
    return []


def check_preview(issue_text: str) -> list[str]:
    """Check the Preview line (line 2). Same steps as check_subject."""
    lines: list[str] = issue_text.splitlines()
    # Check the length first, so lines[1] never raises IndexError.
    if len(lines) < 2 or not lines[1].startswith("Preview:"):
        return ["preview is missing"]
    preview: str = lines[1].removeprefix("Preview:").strip()
    if preview == "":
        return ["preview is empty"]
    if len(preview) > 90:
        return ["preview is too long"]
    return []


def check_greeting(issue_text: str) -> list[str]:
    """The reader must be greeted with {{first_name}}."""
    # `in` is True when the small text is found anywhere in the big text.
    if "{{first_name}}" in issue_text:
        return []
    return ["greeting is missing"]


def check_link(issue_text: str) -> list[str]:
    """Exactly one link. "](http" also finds links that start https."""
    links: int = issue_text.count("](http")
    if links == 0:
        return ["link is missing"]
    if links > 1:
        return ["too many links"]
    return []


def check_footer(issue_text: str) -> list[str]:
    """Both footer lines must be there, as the last two lines of the issue."""
    lines: list[str] = issue_text.splitlines()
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


def check_issue(issue_text: str) -> list[str]:
    """Check every rule, in the order of docs/email-rules.md.

    Each check gives back a list; + joins them into one list of all problems.
    """
    return (
        check_subject(issue_text)
        + check_preview(issue_text)
        + check_greeting(issue_text)
        + check_link(issue_text)
        + check_footer(issue_text)
    )
