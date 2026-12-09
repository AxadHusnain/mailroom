# test_issue.py: tests for issue.py (the Issue class and read_issue).
# Run them with:  uv run pytest
#
# The learner decides every case and its expected answer.
# Never change an expected answer just to make a test pass.

from mailroom.issue import Issue, read_issue


def test_issue_01_has_one_link() -> None:
    issue: Issue = read_issue("issues/issue-01.md")
    assert issue.links == ["https://kettlebird.example/steep-club"], (
        "expected one link, got " + str(issue.links)
    )


def test_personalize_puts_the_first_name_in() -> None:
    issue: Issue = read_issue("issues/issue-01.md")
    personal: Issue = issue.personalize("Ayesha")
    assert "Hi Ayesha," in personal.body, "expected 'Hi Ayesha,' in the body"
    assert "{{first_name}}" not in personal.body, "expected no {{first_name}} left"


def test_personalize_leaves_the_unsubscribe_url() -> None:
    issue: Issue = read_issue("issues/issue-01.md")
    personal: Issue = issue.personalize("Ayesha")
    assert "{{unsubscribe_url}}" in personal.body, "expected {{unsubscribe_url}} to stay"
