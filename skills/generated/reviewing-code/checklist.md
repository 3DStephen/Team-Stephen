# Review checklist

Most severe first. Skip what doesn't apply.

## Leaks (every hit is a blocker)
- Secrets: keys, tokens, passwords, `.env` contents, or credentials in code, config, logs, or test data.
- Personal data: addresses, coordinates, health details, and anything on the project's never-commit list.

## Correctness
- Does it do what the done-criteria say, for every case and not just the happy path?
- Edge cases: empty, null, zero, and very large inputs; unicode; timezones; concurrency; retries; partial failure.
- Are errors surfaced, or silently swallowed?

## Security
- Injection (SQL, shell, HTML), `eval`, unvalidated input, missing authorization checks, unsafe deserialization.
- Network calls to hosts the project didn't use before, and servers listening beyond localhost.
- Destructive operations such as deletes and migrations: are they reversible, and are they guarded?

## Tests
- Is the new behavior tested? Would the test fail if the change were reverted?
- Were any tests weakened, skipped, or deleted? Is the reason stated and sound?

## Fit
- Consistent with `DECISIONS.md` and the project's existing patterns?
- New dependencies: who publishes it, why it's needed, whether it's maintained and acceptably licensed.
- Scope: does the diff contain changes the task didn't ask for?
- Did the agent act outside the rules in Team-Stephen's `AGENTS.md`?

## Maintainability
- Names say what things are. No dead code or debugging leftovers. Comments explain why, not what.
