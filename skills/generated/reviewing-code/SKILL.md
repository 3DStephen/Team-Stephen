---
name: reviewing-code
description: Use when reviewing a change before it's pushed or merged, as an agent that didn't write it. A severity-ranked pass for leaks, correctness, security, tests, and fit with DECISIONS.md, ending in a pass or block verdict with evidence.
---

# Reviewing code

1. **Understand the intent.** Read the task's done-criteria and review against those, not against the change you would have written.
2. **Read the whole diff once** (`git diff main...HEAD`) before writing anything, so your findings reflect the full change.
3. **Work through `checklist.md`** (next to this file), most severe sections first. A secret, personal data, or anything on the project's never-commit list (in its `AGENTS.md`) is always a blocker.
4. **Prove what you can.** Run the tests or the scenario you suspect. Mark each finding **confirmed** (reproduced, or certain from the code) or **suspected**.
5. **Write each finding** as `[blocker | major | minor | nit] path:line: what's wrong, why it matters, suggested fix`, most severe first.
6. **Give the verdict:** **pass**, or **block** with the blockers listed. A block stands until Stephen overrides it. List what you didn't check.

Security findings about a public repo stay out of it until they're fixed. Put them in the state repo's `held/` folder, and say only "held" in anything public.

Keep to findings that matter. Ten nits hide one blocker.
