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

## Usage

Run `convert.py` from the command line:

```bash
python3 convert.py 10 ft m
python3 convert.py 3.048 m ft
python3 convert.py 1 cfs lps
python3 convert.py 28.316846592 lps cfs
```

Run the test suite with:

```bash
pytest
```

Note: Conversions use the international foot (`1 ft = 0.3048 m`), not the US survey foot.
