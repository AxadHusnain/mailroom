# test_subscribers.py: tests for subscribers.py.
# Run them with:  uv run pytest
#
# pytest runs every function whose name starts with test_ .
# Each test checks ONE behavior, and its name says which one.
# If an assert in a test is false, that test fails and pytest goes on
# to the next test.

from datetime import date

from mailroom.subscribers import SUBSCRIBERS_FILE, Subscriber, count_emails, count_group
from mailroom.subscribers import count_joined_since, next_send, read_subscribers


def test_read_subscribers_gives_24_subscribers() -> None:
    subscribers: list[Subscriber] = read_subscribers(SUBSCRIBERS_FILE)
    assert len(subscribers) == 24, "expected 24 subscribers, got " + str(len(subscribers))


def test_read_subscribers_first_row_is_ayesha() -> None:
    # The first row after the header, each column in the right field.
    first: Subscriber = read_subscribers(SUBSCRIBERS_FILE)[0]
    assert first.first_name == "Ayesha", "expected Ayesha, got " + first.first_name
    assert first.last_name == "Khan", "expected Khan, got " + first.last_name
    assert first.group == "tea-curious", "expected tea-curious, got " + first.group
    assert first.joined_on == date(2026, 9, 14), "expected 2026-09-14, got " + str(first.joined_on)


def test_count_emails_counts_every_subscriber() -> None:
    subscribers: list[Subscriber] = read_subscribers(SUBSCRIBERS_FILE)
    total_emails: int = count_emails(subscribers)
    assert total_emails == 24, "expected 24 emails, got " + str(total_emails)


def test_count_group_counts_only_that_group() -> None:
    subscribers: list[Subscriber] = read_subscribers(SUBSCRIBERS_FILE)
    daily_drinkers: int = count_group(subscribers, "daily-drinkers")
    assert daily_drinkers == 8, "expected 8 daily-drinkers, got " + str(daily_drinkers)


def test_count_joined_since_includes_the_cutoff_day() -> None:
    # With the run date 2026-11-20, 7 subscribers joined in the last 30 days
    # (someone who joined on the cutoff day, 2026-10-21, counts).
    subscribers: list[Subscriber] = read_subscribers(SUBSCRIBERS_FILE)
    recent: int = count_joined_since(subscribers, date(2026, 11, 20), 30)
    assert recent == 7, "expected 7 joined in 30 days, got " + str(recent)


def test_next_send_is_first_monday_of_next_month() -> None:
    send_day: date = next_send(date(2026, 11, 20))
    assert send_day == date(2026, 12, 7), "expected 2026-12-07, got " + str(send_day)


def test_next_send_rolls_over_to_january() -> None:
    # From December, the month AND the year change.
    send_day: date = next_send(date(2026, 12, 7))
    assert send_day == date(2027, 1, 4), "expected 2027-01-04, got " + str(send_day)
