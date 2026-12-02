---
name: curating-records
description: Use when recording a finished task, deciding a decision proposal, rolling up a ledger, tidying the state repo, or correcting a run file. Keeps each project's DECISIONS.md and LEDGER.md small, current, and free of contradictions, and keeps project history out of the state repo.
---

# Curating records

Only the manager and the curator do this. Each project's records sit at its repo's root, and changes to them go straight to `main`. A project without them gets them through `skills/generated/starting-a-project/`; the templates are next to this file.

| | `DECISIONS.md` | `LEDGER.md` |
|---|---|---|
| Holds | Rules in force, with reasons | What happened, one line per task |
| Order | By ID | Newest first |
| Changes by | Editing: add, replace, delete | New lines at the top; old lines rolled up |
| Cap | 25 entries | 40 entries |

## Recording a finished task

1. Write the ledger line from the task's report (in a scheduled run, its line and notes in the run file) at the top of the project's `LEDGER.md`, directly under the `---` line. Keep any `Learned:` note word for word. When the task is being merged, the line goes in the merge commit (`skills/generated/merging-reviewed-work/`).
2. Decide any decision proposals (below).
3. Delete the task from `queue.md` in the state repo, and push both repos.

## Deciding a decision proposal

1. **Does a future agent need it?** Accept only rules an agent couldn't infer from the code or the framework and would plausibly get wrong without. Otherwise reject.
2. **Could a tool enforce it?** If a test, linter, or permission can carry the rule, do that, or queue it as a task. Enforced rules don't need prose.
3. **Does it conflict with an existing decision?** Then the new one replaces the old: delete the old entry in the same change and add `Replaces: D-n`. Never leave two active rules on one topic.
4. **Write it** in the format at the top of `DECISIONS.md`: the next unused ID, the rule in one line, `Why:` in one line, and `Since:` with the date.
5. **Over the cap?** Merge, promote, or retire something first.

## Rolling up a ledger

When a `LEDGER.md` passes 40 entries:

1. Keep the newest 20 at the top.
2. Summarize the older ones by month at the top of `LEDGER-HISTORY.md`, beside it: three to six bullets per month on themes, outcomes, and anything still open. Copy every `Learned:` note across unchanged, because the teacher draws on them.
3. Delete the rolled-up lines from `LEDGER.md`. Git keeps the originals.

## Tidying the state repo

- The queue holds open work only. A merged or dropped task leaves it, and its ledger line goes in its project.
- Delete run files older than 30 days. Git keeps them.
- Correct a run file you didn't write with one line headed `Correction by the <persona>, HH:MM:` (the clock's time as you write it, in the state repo's time zone), at the end, or just above a `run ended` line, which must stay last. Never edit the run's own lines.
- Anything that belongs to one project (backlog items, design notes, reports) moves into that project. A held security report moves once its fix is merged.

## Promote, don't accumulate

A decision that has become "how we do things" belongs where agents meet it anyway: a skill, a persona limit, a linter rule, or the project's `AGENTS.md`. Move it there and delete it from `DECISIONS.md`.
