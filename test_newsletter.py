# test_newsletter.py: tests for newsletter.py.
# Run them with:  uv run pytest
#
# The learner decides every case and its expected answer.
# Never change an expected answer just to make a test pass.

from newsletter import check_subject


def test_check_subject_accepts_a_short_subject() -> None:
    text: str = "Subject: The Steep Club opens Monday\nPreview: Your monthly tea box."
    problems: list[str] = check_subject(text)
    assert problems == [], "expected no problems, got " + str(problems)


def test_check_subject_accepts_exactly_50_characters() -> None:
    # "Your Steep Club box ships on Monday with new teas." is 50 characters.
    text: str = "Subject: Your Steep Club box ships on Monday with new teas.\nPreview: Hi."
    problems: list[str] = check_subject(text)
    assert problems == [], "expected no problems, got " + str(problems)


def test_check_subject_rejects_51_characters() -> None:
    # "Your Steep Club box ships on Monday with fresh teas" is 51 characters.
    text: str = "Subject: Your Steep Club box ships on Monday with fresh teas\nPreview: Hi."
    problems: list[str] = check_subject(text)
    assert problems == ["subject is too long"], "expected too long, got " + str(problems)


def test_check_subject_counts_an_emoji_by_its_pieces() -> None:
    # "👍🏽" is 2 pieces (thumbs up + skin tone), so this subject LOOKS like
    # 50 characters but len() counts 51. The learner chose: count pieces,
    # so it is too long.
    # "Your Steep Club box ships on Monday with new tea" is 48 characters.
    text: str = "Subject: 👍🏽 Your Steep Club box ships on Monday with new tea\nPreview: Hi."
    problems: list[str] = check_subject(text)
    assert problems == ["subject is too long"], "expected too long, got " + str(problems)


def test_check_subject_rejects_an_empty_subject() -> None:
    text: str = "Subject:\nPreview: Hi."
    problems: list[str] = check_subject(text)
    assert problems == ["subject is empty"], "expected empty, got " + str(problems)


def test_check_subject_rejects_a_subject_of_only_spaces() -> None:
    text: str = "Subject:      \nPreview: Hi."
    problems: list[str] = check_subject(text)
    assert problems == ["subject is empty"], "expected empty, got " + str(problems)


def test_check_subject_rejects_a_missing_subject_line() -> None:
    text: str = "Preview: Your monthly tea box.\n\nHi {{first_name}},"
    problems: list[str] = check_subject(text)
    assert problems == ["subject is missing"], "expected missing, got " + str(problems)
