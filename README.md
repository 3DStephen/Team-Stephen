# Team-Stephen

How I run a small team of AI agents on my projects. A fresh agent starts with nothing, reads one short file, and has what it needs to do one task well: who to be, how we work, and where the project's history lives.

It's plain Markdown and one small check script, so it works in any harness that can read files: Claude Code (on the web, on a schedule, or on a computer), Codex, Cursor, Copilot, or an agent built on an API. I'm using it to learn agentic AI development, so the principles below matter as much as the files.

## Three kinds of repo

| Repo | Holds | Visibility |
|---|---|---|
| **Team-Stephen** (this one) | How the team works: rules, personas, skills, routines | Public |
| **Each project** | The work, plus its own records: `DECISIONS.md`, `LEDGER.md`, `BACKLOG.md`, design notes, reports | Its own; private by default |
| **TeamStephen-state** | Only what runs have to share across projects: the task queue, open questions, reminders, usage, run logs, quizzes | Private |

Records live with the work, so a public project shows its decisions and history, and a private one keeps them private. Nothing has to be filtered on the way out.

## How work flows

```
 Stephen ──request──▶ manager ──task──▶ queue ──▶ dev shift (engineer)
    ▲                                                  │ branch claude/T12
    │                                                  ▼
    └── morning report ◀── merge + ledger line ◀── fresh reviewer: pass or block
```

1. **Stephen asks**, often by voice. The manager (`personas/manager.md`) turns the request into a task with testable done-criteria and puts it on the queue. Asking for a change approves it; anything the team proposes waits for his OK.
2. **The dev shift**, a scheduled run, works approved tasks one at a time: a branch per task, the project's checks, and a review by a fresh agent before anything is pushed. It logs a line after every task, so a run cut off by a usage limit still leaves a record.
3. **The morning run** checks that log against git, squash-merges what passed into `main` with its ledger line, and reports exactly what happened, including what didn't.
4. **Every scheduled run ends with a push** to Stephen's phone when it has something to report. The run's session stays open, so his reply there is a chat with the manager: answers, approvals, new tasks.
5. **Questions** collect in one numbered list with options and a recommendation, so they can be answered by voice: "Q3: B".
6. **The teacher** turns the `Learned:` notes in ledgers into short quizzes, so the work keeps teaching.

Interactive work follows the same steps in one session: a brief instead of a queue entry, and a pull request where the harness can open one.

## What's here

| Path | Purpose |
|---|---|
| `AGENTS.md` | The one file every agent reads: start-up steps, rules, where things live, and generated lists of personas and skills |
| `CLAUDE.md` | Points Claude Code at `AGENTS.md` |
| `personas/` | **Who**: manager, engineer, designer, reviewer, teacher, curator |
| `skills/` | **How**, written by a human, in the open Agent Skills format |
| `skills/generated/` | **How**, written by an agent |
| `routines/` | Standing briefs for scheduled runs: dev shift, morning, status, evening |
| `scripts/check.py` | Validates all of the above, plus any project's records; `--fix` regenerates the lists |
| `DECISIONS.md`, `LEDGER.md`, `BACKLOG.md` | This repo's own records |

## Principles

1. **Small core, everything else on demand.** Every agent reads `AGENTS.md`, one persona, and its project's records. A skill is opened only when its one-line description matches the work, so the descriptions are the routing table.
2. **Stable vs. volatile.** Repos say how we work. The brief says what to do now.
3. **Personas say who; skills say how.** Each procedure lives in one skill, shared by every persona that needs it.
4. **Current state vs. history.** `DECISIONS.md` is edited (rules in force), `LEDGER.md` only gains lines (what happened), and the queue holds only open work.
5. **Agents propose; one writer records.** Ledger lines, decisions, and lessons come back in reports, and the manager writes them.
6. **Records live with the work.** Privacy follows the project's repo. Only what crosses projects goes in the private state repo.
7. **Approve the task, not every step.** One approval per task lets scheduled runs work while I'm away; checks and an independent review guard the merge.
8. **Log as you go.** Any run can be cut off, so it writes its state to git after every step, never holding it in memory.
9. **Instructions guide; tools enforce.** Growing files have caps, and the check script enforces them. A rule that can be a test, a linter, or a permission should become one.
10. **Every mistake is a bug in the framework.** When an agent gets something wrong, fix the brief template, persona, or skill so the next one doesn't.

## Running it

**Scheduled runs (cloud).** Each routine is a scheduled task whose prompt is one line, such as "Run `routines/dev-shift.md` in Team-Stephen." Attach Team-Stephen, TeamStephen-state, and every project the run works on. A run reaches only the repos attached to its scheduled task, so a project that joins must be added to every scheduled task. A cloud task also gets your account's connectors unless you remove them, and no routine needs one. A cloud run can't reach your computer, so it can't read usage (`skills/generated/checking-usage/`). Allow the PushNotification tool in each scheduled task: a run with something to report ends with a push to your phone (`skills/generated/notifying-stephen/`), and each run gets its own session, which stays open for your reply. A run is one session that may play several personas in turn; they hand off through files, never through memory.

**Chat.** Reply in a scheduled run's session, or open a session with TeamStephen-state attached, plus any project you'll work on, and talk to the manager.

**On a computer.** Keep the repos side by side in one folder, so agents find each other's checkouts. No environment variables needed.

**A new project** joins with `skills/generated/starting-a-project/`: an `AGENTS.md` that points here, a `CLAUDE.md`, and its own records.

**Checking.**

```
python3 scripts/check.py                    # validate this repo and its records ("python" on Windows)
python3 scripts/check.py --fix              # also regenerate the lists in AGENTS.md
python3 scripts/check.py --project <path>   # also check a project's records
```

## Growing it

- **A procedure** that more than one task needs becomes a skill (`skills/generated/creating-a-skill/`). Agents put theirs in `skills/generated/`; mine go in `skills/`.
- **A new kind of work** becomes a persona: a page at most, mostly limits, done-criteria, and a skill shortlist.
- **An agent got it wrong:** find the layer that failed (the brief, the persona, a skill, or a missing check) and fix that layer.
- **When the check warns,** run the curator (`personas/curator.md`) to roll up ledgers and prune decisions.

## Harness notes

- **Claude Code** loads `CLAUDE.md`, which imports `AGENTS.md`. The prompt you type is the brief; nothing else is needed. Its subagents are how the dev shift gets a fresh reviewer, and that works in a scheduled run.
- **Codex, Cursor, Copilot, and most others** read `AGENTS.md` directly. Several also load skills natively from their own folders, one level deep, so link each skill folder rather than `skills/` itself. The list in `AGENTS.md` makes that optional.
- **Your own agent** (API or SDK): put `AGENTS.md`, the persona, the project's records, and the brief in the system prompt, and give it a tool to read files.
