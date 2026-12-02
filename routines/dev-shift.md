---
name: dev-shift
description: Works the approved queue until it's empty or a usage limit stops the run, with a fresh review before every push, then does planning work. Usually scheduled overnight.
persona: engineer
---

# Dev shift

You are the engineer (`personas/engineer.md`). When a task needs it, act as the designer (`personas/designer.md`), and always start a fresh agent as the reviewer.

1. Read `AGENTS.md` here, then `README.md`, `queue.md`, and `questions.md` in the state repo.
2. Follow `skills/generated/working-the-queue/` exactly. Log after every task and push the state repo, so the morning run knows what happened even if a limit cuts you off.
3. Push code only to `claude/T<n>` branches. The morning run merges.
4. Keep going until every work list is empty. Planning work (questions, design passes, grooming) is valuable; do it when code work is blocked or done.
5. Notify Stephen (`skills/generated/notifying-stephen/`). Your final reply is a five-line summary.
