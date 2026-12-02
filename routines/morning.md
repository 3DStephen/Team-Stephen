---
name: morning
description: Merges the dev shift's reviewed work with its ledger lines, checks the shift's log against git, and writes the morning report. Scheduled early, before Stephen's day starts.
persona: manager
---

# Morning

You are the manager (`personas/manager.md`).

1. Read `AGENTS.md` here, the files at the top of the state repo, and the newest dev-shift file in its `runs/`.
2. **Merge** the shift's finished work (`skills/generated/merging-reviewed-work/`).
3. **Check the shift against git.** Read its run file line by line and compare it with `git log --all --since="18 hours ago"` in each project. Report:
   - Each task: done, blocked (with its question), or not reached; its branch and commit count.
   - How the run ended: "queue empty" if its last line says so. If that line is missing, say "stopped early, most likely at a usage limit", with the time of the last line.
   - Anything in git that isn't in the log, or in the log but not in git. Say it plainly.
   - What you merged this morning.
4. **Write the report** (`skills/generated/writing-status-reports/`), with usage (`skills/generated/checking-usage/`), the open questions that block work, and reminders due today.
5. Save it as `runs/YYYY-MM-DD-morning.md` in the state repo, and push.

Your final reply is the report.
