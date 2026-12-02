---
name: checking-usage
description: Use when reading Claude usage limits (usually in the evening run) or when a report needs the week's usage pace. Records the reading exactly as shown, works out the pace, and says what to do when usage is behind or nearly out.
---

# Checking usage

## Reading the limits (needs Stephen's computer)

1. With the built-in browser tools (their names contain `Claude_Browser`), open `https://claude.ai/settings/usage` and read the page text.
2. Record the current-session and weekly percentages used, and each reset time, exactly as shown.
3. Add a row at the top of `usage.md` in the state repo.
4. If the browser tools are missing or the page doesn't load, write "not available" in each column and say why in one line. Never estimate.

A cloud run can't see its own token use or these limits, so only a run on Stephen's computer can take a reading.

## Reporting usage (every report)

- The latest reading and its age. Older than six hours: say "stale".
- **The week's pace:** expected = (hours since the weekly window started ÷ 168) × 100. The window started 168 hours before the weekly reset. Report "used X%, pace Y%".
- If used is more than 10 points behind pace, say so and name the work the team will add to use it (`skills/generated/grooming-the-backlog/`).
- If used is 90% or more, make sure the queue already holds the work for right after the reset, and say so.
