# Decisions: <project>

The rules in force for this project, and why. Every agent reads all of this at the start of a task and follows it, even when it would choose differently.

- **Only the manager or curator edits this file.** Everyone else proposes changes in their report.
- **Current state, not history.** When a decision replaces another, the old one is deleted in the same change. Git keeps the past.
- **At most 25 entries.** A rule that a test, linter, skill, or the project's `AGENTS.md` now carries moves there and leaves this file.

Format: a `### D-<n> · <the rule, in one line>` heading, then `Why:` and `Since:` lines, plus `Replaces:` when it replaced something. IDs are never reused.

---
