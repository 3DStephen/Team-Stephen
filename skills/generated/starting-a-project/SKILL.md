---
name: starting-a-project
description: Use when a repo joins the team, whether new or existing. Adds an AGENTS.md that points agents to Team-Stephen, a CLAUDE.md, and the project's own records, moves the project's history out of the state repo, and keeps the repo private unless Stephen says otherwise.
---

# Starting a project

A project joins the team by pointing its agents here and keeping its own records. Do it on a branch, `claude/<task id>`, like any other change.

1. **Visibility.** A new repo is private. Make it public only when Stephen says so: then everything in it is public, records included.
2. **AGENTS.md.** Copy `project-agents-template.md` (next to this file) to the project's root and fill in every line. If the project already has an `AGENTS.md`, add the template's first paragraph at its top and any Project lines it's missing.
3. **CLAUDE.md.** If there's none, create one containing `@AGENTS.md`. If there is one, add `@AGENTS.md` as its first line and leave the rest alone.
4. **Records.** Create `DECISIONS.md` and `LEDGER.md` from the templates in `skills/generated/curating-records/`, and a `BACKLOG.md` with a heading per area. An existing decisions file keeps every rule's meaning. If it's a list of rules, only its format changes. If it grew as a dated log, keep it whole as `DECISIONS-HISTORY.md`, and put in `DECISIONS.md` only the rules still in force that no other file already carries.
5. **History.** Move what the state repo holds about this project into it: backlog items to `BACKLOG.md`, design notes to `designs/`, reports to `reports/`, and finished tasks to `LEDGER.md` as ledger lines. Into a public project, move nothing that isn't safe to publish yet, such as an unfixed security finding.
6. **Check** from the project's root: `python3 <path to Team-Stephen>/scripts/check.py --project .`
7. **Scheduled runs.** A run reaches only the repos attached to its scheduled task. Ask Stephen before changing any scheduled task to attach this repo, then update the list in the state repo's `README.md`.
