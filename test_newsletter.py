# test_newsletter.py: tests for checks.py.
# Each test turns its text into an Issue with issue_from_text first.
# Run them with:  uv run pytest
#
# The learner decides every case and its expected answer.
# Never change an expected answer just to make a test pass.

from pathlib import Path

from mailroom.checks import check_issue, check_subject
from mailroom.issue import issue_from_text


def test_check_subject_accepts_a_short_subject() -> None:
    text: str = "Subject: The Steep Club opens Monday\nPreview: Your monthly tea box."
    problems: list[str] = check_subject(issue_from_text(text))
    assert problems == [], "expected no problems, got " + str(problems)


def test_check_subject_accepts_exactly_50_characters() -> None:
    # "Your Steep Club box ships on Monday with new teas." is 50 characters.
    text: str = "Subject: Your Steep Club box ships on Monday with new teas.\nPreview: Hi."
    problems: list[str] = check_subject(issue_from_text(text))
    assert problems == [], "expected no problems, got " + str(problems)


def test_check_subject_rejects_51_characters() -> None:
    # "Your Steep Club box ships on Monday with fresh teas" is 51 characters.
    text: str = "Subject: Your Steep Club box ships on Monday with fresh teas\nPreview: Hi."
    problems: list[str] = check_subject(issue_from_text(text))
    assert problems == ["subject is too long"], "expected too long, got " + str(problems)


def test_check_subject_counts_an_emoji_by_its_pieces() -> None:
    # "👍🏽" is 2 pieces (thumbs up + skin tone), so this subject LOOKS like
    # 50 characters but len() counts 51. The learner chose: count pieces,
    # so it is too long.
    # "Your Steep Club box ships on Monday with new tea" is 48 characters.
    text: str = "Subject: 👍🏽 Your Steep Club box ships on Monday with new tea\nPreview: Hi."
    problems: list[str] = check_subject(issue_from_text(text))
    assert problems == ["subject is too long"], "expected too long, got " + str(problems)


def test_check_subject_rejects_an_empty_subject() -> None:
    text: str = "Subject:\nPreview: Hi."
    problems: list[str] = check_subject(issue_from_text(text))
    assert problems == ["subject is empty"], "expected empty, got " + str(problems)


def test_check_subject_rejects_a_subject_of_only_spaces() -> None:
    text: str = "Subject:      \nPreview: Hi."
    problems: list[str] = check_subject(issue_from_text(text))
    assert problems == ["subject is empty"], "expected empty, got " + str(problems)


def test_check_subject_rejects_a_missing_subject_line() -> None:
    text: str = "Preview: Your monthly tea box.\n\nHi {{first_name}},"
    problems: list[str] = check_subject(issue_from_text(text))
    assert problems == ["subject is missing"], "expected missing, got " + str(problems)


# ---------- check_issue: all the rules in docs/email-rules.md ----------
# Each test text below is a small, good issue with ONE thing changed.
# The ( ... ) lets one long text go over several lines, joined with +.


def test_check_issue_accepts_issue_01() -> None:
    text: str = Path("issues/issue-01.md").read_text()
    problems: list[str] = check_issue(issue_from_text(text))
    assert problems == [], "expected no problems, got " + str(problems)


def test_check_issue_rejects_a_91_character_preview() -> None:
    # The preview text below is 91 characters (the rule allows 90).
    text: str = (
        "Subject: The Steep Club opens Monday\n"
        + "Preview: Your monthly tea box, hand-chosen by our blenders. Founding members get the first box free.\n"
        + "Hi {{first_name}},\n"
        + "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
        + "Steep well,\n"
        + "You're getting this because you joined the waitlist.\n"
        + "Unsubscribe: {{unsubscribe_url}}"
    )
    problems: list[str] = check_issue(issue_from_text(text))
    assert problems == ["preview is too long"], "expected preview too long, got " + str(problems)


def test_check_issue_rejects_a_missing_first_name() -> None:
    text: str = (
        "Subject: The Steep Club opens Monday\n"
        + "Preview: Your monthly tea box.\n"
        + "Hi there,\n"
        + "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
        + "Steep well,\n"
        + "You're getting this because you joined the waitlist.\n"
        + "Unsubscribe: {{unsubscribe_url}}"
    )
    problems: list[str] = check_issue(issue_from_text(text))
    assert problems == ["greeting is missing"], "expected greeting missing, got " + str(problems)


def test_check_issue_rejects_two_links() -> None:
    # The second link starts with http:// and still counts as a link.
    text: str = (
        "Subject: The Steep Club opens Monday\n"
        + "Preview: Your monthly tea box.\n"
        + "Hi {{first_name}},\n"
        + "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
        + "[See our teas](http://kettlebird.example/teas)\n"
        + "Steep well,\n"
        + "You're getting this because you joined the waitlist.\n"
        + "Unsubscribe: {{unsubscribe_url}}"
    )
    problems: list[str] = check_issue(issue_from_text(text))
    assert problems == ["too many links"], "expected too many links, got " + str(problems)


def test_check_issue_rejects_no_footer_and_no_greeting() -> None:
    text: str = (
        "Subject: The Steep Club opens Monday\n"
        + "Preview: Your monthly tea box.\n"
        + "Hi there,\n"
        + "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
        + "Steep well,"
    )
    problems: list[str] = check_issue(issue_from_text(text))
    assert problems == ["greeting is missing", "footer is missing"], (
        "expected greeting and footer missing, got " + str(problems)
    )


def test_check_issue_rejects_a_footer_that_is_not_last() -> None:
    # Both footer lines are here, but above the link, not at the end.
    text: str = (
        "Subject: The Steep Club opens Monday\n"
        + "Preview: Your monthly tea box.\n"
        + "Hi {{first_name}},\n"
        + "You're getting this because you joined the waitlist.\n"
        + "Unsubscribe: {{unsubscribe_url}}\n"
        + "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
        + "Steep well,"
    )
    problems: list[str] = check_issue(issue_from_text(text))
    assert problems == ["footer is not last"], (
        "expected footer not last, got " + str(problems)
    )
