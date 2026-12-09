# mailroom: the package. A folder of .py files with this __init__.py in it
# is a package, so its files are imported as mailroom.<module>, e.g.
#   from mailroom.subscribers import count_emails
#
# One module per job:
#   subscribers.py  the subscribers file and its dates (next send day)
#   issue.py        reading a newsletter issue file
#   checks.py       checking an issue against docs/email-rules.md
#   commands.py     the command line (`uv run mailroom ...`); the ONLY module that prints
