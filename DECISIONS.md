# Decisions: Team-Stephen

The rules in force for this project, and why. Every agent reads all of this at the start of a task and follows it, even when it would choose differently.

- **Only the manager or curator edits this file.** Everyone else proposes changes in their report.
- **Current state, not history.** When a decision replaces another, the old one is deleted in the same change. Git keeps the past.
- **At most 25 entries.** A rule that a test, linter, skill, or the project's `AGENTS.md` now carries moves there and leaves this file.

Format: a `### D-<n> · <the rule, in one line>` heading, then `Why:` and `Since:` lines, plus `Replaces:` when it replaced something. IDs are never reused.

---

### D-1 · Professional work only
No personas, skills, or routines for personal life, and no personal details anywhere in this repo.
Why: the team was narrowed to project work when it moved here, and this repo is public.
Since: 2026-12-01

### D-2 · Scheduled runs merge with git, not pull requests
The dev shift pushes `claude/T<n>` branches and the morning run squash-merges them; neither opens a pull request.
Why: scheduled cloud runs are proven to push branches and `main`, but opening and merging pull requests from one hasn't been tested (see `BACKLOG.md`).
Since: 2026-11-19
