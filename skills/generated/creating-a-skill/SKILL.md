---
name: creating-a-skill
description: Use when adding or changing a skill, persona, or routine in Team-Stephen. Covers where it goes, folder layout, frontmatter, writing a description that triggers at the right time, and keeping it short.
---

# Creating a skill

Add a skill when more than one task needs a procedure that an agent would otherwise get wrong or have to rediscover. One-off instructions belong in a brief.

## Where it goes

- **Written by an agent**, including when Stephen asked for it: `skills/generated/<name>/`.
- **Written by Stephen:** `skills/<name>/`.
- **Needed by one project only**, or it would reveal private work: in that project's repo, in a `skills/` folder its `AGENTS.md` names. Never here, because this repo is public.

Names must be unique across both folders, because personas list skills by name.

## Layout

```
skills/generated/<name>/
  SKILL.md        required: frontmatter, then the procedure
  <detail>.md     optional: loaded only when SKILL.md points to it
  scripts/        optional: code for steps that must be exact
```

`<name>` is lowercase words joined by single hyphens, and it must match the folder. An -ing verb reads well (`reviewing-code`). This is the open Agent Skills format, so the same folder also works in harnesses that load skills natively.

## Frontmatter

```yaml
---
name: reviewing-code
description: Use when <situation>. <What it does or produces>.
---
```

The description is the routing table: agents decide whether to open the skill from that line alone. Say *when* to use it, in the words a task would actually use, and make it distinct from every other skill's description. Avoid a colon followed by a space inside it, which breaks YAML parsers; quote the whole value if you need one.

## Body

- A numbered procedure in the imperative. Aim for under 60 lines, and push detail into extra files that the procedure points to.
- Steps that must be exact (validation, formatting, deploys) become a script that the skill tells the agent to run.
- No persona talk beyond "act as the designer" when a step needs one. Any persona might use it.

## Personas and routines

- Add the skill to the `skills:` list of each persona that commonly needs it. A persona is a mission, a workflow, limits, done-criteria, and a skill list, in about 50 lines at most. Procedures go in skills, never in personas.
- A routine is a standing brief for a scheduled run, not a skill: `routines/<name>.md` with `name`, `description`, and `persona` in its frontmatter, then steps that each point to the skill doing the work. Keeping procedures in skills lets chat sessions use them too.

## Finish

Run `python3 scripts/check.py --fix` to validate everything and regenerate the lists in `AGENTS.md`.
