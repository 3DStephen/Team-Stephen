---
name: working-the-queue
description: Use when running approved tasks from the queue, usually in a dev shift. Sets the work order, the steps for each task including a fresh review before any push, and the log line to write after every task so a cut-off run still leaves a record.
---

# Working the queue

Keep working until nothing useful is left or a usage limit stops the session. You can be cut off at any moment, so log as you go.

## Before the first task

Create `runs/YYYY-MM-DD-dev-shift.md` in the state repo with the start time, and push it.

## Work order

1. Tasks with the status **Approved** in `queue.md`, from the top.
2. Then planning work: questions (`skills/generated/asking-questions/`), design passes (`skills/generated/doing-a-design-pass/`), then grooming (`skills/generated/grooming-the-backlog/`).

## Each task

1. Set it to Running in `queue.md`, and push the state repo.
2. Branch `claude/T<n>` from the latest `main`. Install dependencies once per repo if needed.
3. Make the change in small commits as Claude, following the project's `AGENTS.md`.
4. Run the project's checks (its `AGENTS.md` lists them).
5. **Review before pushing.** Start a fresh agent as the reviewer (`personas/reviewer.md`) with the task's row and the branch, never your own context. If you can't start one, go through `skills/generated/reviewing-code/checklist.md` yourself and log the review as "self"; the morning run reviews it again before merging.
6. **Never push a leak.** If the review finds a secret or personal data, remove it from every commit on the branch, or push nothing and block the task. Otherwise push the branch, and set the task to Done (review pass or self) or Blocked (review block, with the reasons).
7. **Append one line to the run file, then push the state repo:**
   `HH:MM–HH:MM | T<n> | done/blocked | claude/T<n> | <n> commits | checks pass/fail | review pass/self/block | Q<n> or none | note`
   Under it, add your report's *Not verified*, *Follow-ups*, and *Decision proposals*, if any (`skills/generated/reporting-back/`). End the note with `Learned:` when something surprised you.
8. If a task needs a decision, a new kind of action, money, or a design that isn't approved: stop, ask (`skills/generated/asking-questions/`), log it as blocked, and move on.

## Each planning item

Append `HH:MM–HH:MM | planning | what you produced | file`.

## Ending

When every list is empty, append `run ended: queue empty at HH:MM`, make sure `queue.md` is current, and push. If you're cut off, the morning run reads the log as it stands.
