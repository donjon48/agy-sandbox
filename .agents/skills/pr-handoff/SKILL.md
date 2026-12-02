---
name: pr-handoff
description: Use when a task in this repo is finished and ready for review, to open a pull request that Claude can review and the owner can merge from a tablet.
---

# PR handoff

## Before you open the pull request

1. Confirm you are on your task branch, not `main`.
2. Run the tests that apply and note the result. If there are no tests, say so.
3. Read your own diff against the "What never goes in this repo" list in AGENTS.md. Remove anything that matches.
4. Push the branch.

## Open the pull request

Open it against `main`. Keep the title short and start it with the task name from the branch.

Use this description:

```
## What changed
One or two sentences in plain words.

## Files
Each file touched, and why.

## How I tested it
The commands you ran and what they showed. Say plainly if something was not tested.

## Open questions
Anything you guessed at or were unsure about. Write "None" if there are none.

## Risk
What could break, and what the reviewer should look at first.
```

## After you open it

Stop there. Don't merge, and don't push more commits unless the reviewer asks for changes.

## When you push fixes after a review

Fixes are not finished until the pull request shows them. After you push:

1. Post a comment on the pull request that lists each review item and what you did about it, in the same order as the review. If you skipped or changed an item, say why.
2. Update the pull request description so the Files and How I tested it sections match the branch as it is now.
3. Stop again and leave it for the next review.
