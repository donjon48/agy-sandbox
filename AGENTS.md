# AGENTS.md

Rules for any agent working in this repo, whether Antigravity, Claude or another tool.

## What this repo is

A public test bench. Antigravity does the work on a branch and opens a pull request. Claude reviews it. The owner merges from the GitHub app. Everything here is public, so treat every file as if a stranger will read it.

## Branches and pull requests

- Start every task on a new branch. Antigravity uses `agy/<short-task-name>`. Claude uses `claude/<short-task-name>`.
- Never commit or push to `main`. It only changes through a merged pull request.
- One task per pull request. Keep it small enough to review on a tablet.
- When the task is done, follow `.agents/skills/pr-handoff/SKILL.md` to open the pull request.
- Don't merge your own pull request. Leave it for review.

## What never goes in this repo

- Names, addresses, emails, phone numbers, or anything that points to a real person or property.
- Municipal, client, volunteer or congregation material of any kind.
- Keys, tokens, passwords or `.env` files.

If a task seems to need any of these, stop and ask.

## Safety

- Ask before deleting files, installing packages, or running anything that reaches outside this repo folder.
- Don't rewrite git history. No force pushes, and no rebasing a branch someone else pushed.
- If you add code, add a test and say how to run it.

## Skills

Shared skills live in `.agents/skills/<name>/SKILL.md`. Read the matching skill before starting a task it covers.
