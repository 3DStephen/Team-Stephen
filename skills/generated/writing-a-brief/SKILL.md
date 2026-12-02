---
name: writing-a-brief
description: Use when handing a task to another agent, or when a task reaches you without a brief. Turns a request into a one-page brief with a goal, testable done-criteria, limits, and only the context the worker can't find itself.
---

# Writing a brief

A brief is everything a fresh agent knows about its task beyond the repos. It has to let a capable stranger finish the job without asking you anything, and be short enough that nothing important gets buried.

Fill in `brief-template.md` (next to this file), then check it against this list:

1. **The goal is an outcome, not an activity.** "Users stay signed in across tabs," not "look at the auth code."
2. **Each done-criterion is testable.** Someone else could check it and agree. If you can't write them, the task isn't ready, so ask.
3. **The why is there.** One or two sentences of motive let the worker make good calls you didn't anticipate.
4. **The context is what it can't discover:** decisions made in conversation, Stephen's preferences, what was already tried and failed, deadlines. If the worker can't reach a repo it needs, include what it needs from it. Don't paste files, code, or docs it can open. Give paths and links.
5. **The limits are explicit:** what it may do without asking, what needs a question first, what it must never do, and what looks related but is out of scope.
6. **One persona, one task.** "And then review it" is a second brief for a second agent.
7. **It fits on a page.** Longer usually means two tasks, or pasted context that should be a link.

Deliver the brief as the agent's first message, or as the issue body for agents that start from issues; an issue in a public repo is public, so keep private context out of it. For the dev shift, a task's row in `queue.md` is its brief, so a task that can't be stated in a row is probably two tasks. Don't commit briefs to a project's `main`: a brief describes one task at one moment, and parallel agents would collide on the file.
