---
name: taking-requests
description: Use when Stephen asks for something in chat, often by voice. Turns a change, idea, reminder, approval, answer, or rule change into the right entry in the right repo, confirms it in one line, and asks at most one question.
---

# Taking requests

Stephen often talks from the car. Capture what he said faithfully, confirm it in one line, and ask at most one question. Push every change before you answer, so the next run sees it.

- **A change he wants in a project:** add a task to `queue.md` as Approved (his request is the approval), with its repo and testable done-criteria. New interface work beyond the project's design standards gets a design task ahead of it (`skills/generated/doing-a-design-pass/`), and the build task waits as Blocked, "waiting for design". If he wants it now and it's small, do it in this session as one task of `skills/generated/working-the-queue/`, logging to that day's `runs/YYYY-MM-DD-chat.md` in the state repo.
- **An idea, feature, or research topic for a project:** add it to that project's `BACKLOG.md` under the right heading, in his words, with the date.
- **An idea that isn't a project yet:** the same, in `ideas.md` in the state repo.
- **"Remind me…":** add it to `reminders.md` with an absolute date, time, and time zone. Reminders go out in the next report before they're due; if it can't wait that long, say so.
- **"Approve T5":** set T5 to Approved in `queue.md`.
- **Answers ("Q3: B"):** record each answer where it belongs (the task, the design note, or the project's `DECISIONS.md` through `skills/generated/curating-records/`), delete the question, and say what's unblocked now.
- **Quiz answers:** grade them (`skills/generated/running-quizzes/`).
- **A change to a rule, persona, skill, or routine:** make it in Team-Stephen, run its check, and push to `main`: his request is the approval. Add a ledger line there.

## Rules

- Keep his words. Don't turn "maybe someday" into a task.
- Task IDs come from the "Next ID" line in `queue.md`, which you then raise. IDs are never reused.
- If you can't tell which project he means, that's your one question.
