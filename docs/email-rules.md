# Rules for every newsletter issue

An issue file must:

1. Start with a line `Subject: ...` of 50 characters or fewer.
2. Then a line `Preview: ...` of 90 characters or fewer.
3. Greet the reader with `{{first_name}}`.
4. Have exactly one main link, written as `[Button text](https://...)`.
5. End with a sign-off, then this two-line footer as plain text:
   - a line that starts `You're getting this because`
   - a line that contains `Unsubscribe: {{unsubscribe_url}}`

**What counts as a character:** one piece as Python's `len()` counts it, so
👍🏽 (thumbs up + skin tone) counts as 2. This was the learner's decision;
see `test_check_subject_counts_an_emoji_by_its_pieces` in `test_newsletter.py`.