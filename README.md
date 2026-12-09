# mailroom

A learning project for the Panaversity **Programming Fundamentals** chapter
(Agent Factory, Chapter 13), built with the **PRIMM-AI+** method:
Predict → Run → Investigate → Modify → Make.

## Run

```
uv run mailroom subscribers
uv run mailroom next-send --run-date 2026-11-20
uv run mailroom check issues/issue-01.md
```

## Test

```
uv run pytest
```

## Check types (strict)

```
uv run pyright
```

See [Agents.md](Agents.md) for everything about this project, the concepts
covered so far, and the rules for working on it.
