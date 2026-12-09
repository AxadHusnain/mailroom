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
