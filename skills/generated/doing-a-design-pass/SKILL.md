---
name: doing-a-design-pass
description: Use when a task or backlog item needs interface or interaction design before it's built. Writes a design note with alternatives, a recommendation, the exact behavior to build, and questions for Stephen, plus a prototype when behavior is unclear.
---

# Doing a design pass

Act as the designer (`personas/designer.md`). Planning is valuable work: spend tokens here freely.

1. A design pass is a task of its own, queued ahead of the task that builds it. Read the project's design standards first and use their vocabulary.
2. On the design task's branch, write `designs/<task id>-<short-name>.md` in the project:
   - The problem, in two lines.
   - Two or three alternatives, each with a text sketch, pros, and cons.
   - Your recommendation and why.
   - The exact behavior the engineer must build.
   - Numbered questions for Stephen, also added to `questions.md` (`skills/generated/asking-questions/`).
3. If basic behavior is unclear, add a small single-file HTML prototype next to the note.
4. The design task is done once the note is reviewed and pushed. The build task stays Blocked, "waiting for design approval", until Stephen approves in chat.
