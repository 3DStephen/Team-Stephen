---
name: merging-reviewed-work
description: Use when putting finished task branches on main, usually in the morning run. Squash-merges only tasks that are done and passed a fresh review, one commit per task with its ledger line, and leaves everything else for Stephen.
---

# Merging reviewed work

Only the manager does this. Goal: `main` gets one clean commit per finished task, with its ledger line.

1. List the `claude/T*` branches in each project repo the run can reach. Skip Team-Stephen: Stephen merges framework changes himself.
2. A branch is ready only if its task is Done in `queue.md` and its run file (the dev shift's, or a `-chat.md` file since the last morning run) shows a passing review. If the review was "self", review the branch now as the reviewer (`personas/reviewer.md`): you didn't write it, so you're fresh. Go on only if it passes. Skip anything else, and say why in the report.
3. For each ready branch, oldest task first, finish its commit before you merge the next:
   - `git checkout main && git pull`, then `git merge --squash claude/T<n>`.
   - Run the project's checks. If any fails, `git reset --hard origin/main`, leave the branch, and ask a question (`skills/generated/asking-questions/`).
   - Add this task's ledger line, and no other, to the top of the project's `LEDGER.md` (`skills/generated/curating-records/`). Link the branch: a commit can't name its own hash.
   - Commit as Claude with the message `T<n>: <task title>` and a two-to-four-line body from the run file. Push `main`.
   - On a merge conflict, abort, leave the branch, and ask.
4. **Check before you report.** For each merge commit, `git show <commit> -- LEDGER.md` must add exactly one line, its own task's. Report the merges as git shows them, never as planned.
5. Delete each merged task from `queue.md`, and push the state repo. Leave the branches; Stephen cleans them up.
