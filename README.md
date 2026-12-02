# agy-sandbox

A public test bench for running Google Antigravity alongside Claude.

## How it works

1. Antigravity works on a branch named `agy/<task>` and opens a pull request.
2. Claude reviews the pull request.
3. The owner merges it from the GitHub app.

`main` is protected, so changes only land through a merged pull request.

Rules for agents are in [AGENTS.md](AGENTS.md). Shared skills are in `.agents/skills/`.

## First test task

Give Antigravity this prompt:

> Add a small Python script, `convert.py`, that converts feet to meters and cubic feet per second to liters per second, both directions, with pytest tests in `tests/`. Follow AGENTS.md and use the pr-handoff skill when you're done.
