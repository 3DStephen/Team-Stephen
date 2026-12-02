#!/usr/bin/env python3
"""Validate Team-Stephen, keep the lists in AGENTS.md current, and check projects' records.

    python3 scripts/check.py                     check this repo, its own records included; exits 1 on errors
    python3 scripts/check.py --fix               also rewrite the persona and skill lists in AGENTS.md
    python3 scripts/check.py --project <path>    also check the records at a project's root (repeatable)

Standard library only, so it runs anywhere an agent does.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"  # skills written by a human
GENERATED = SKILLS / "generated"  # skills written by agents

# Caps. Keep these in sync with skills/generated/curating-records/SKILL.md.
MAX_DECISIONS = 25
MAX_LEDGER_ENTRIES = 40
# Soft size limits, reported as warnings. Every agent reads AGENTS.md, so it has to stay small.
MAX_LINES = {"agents": 150, "persona": 60, "routine": 60, "skill": 100}

SKILL_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")  # the Agent Skills naming rule
LEDGER_ENTRY = re.compile(r"^- (\d{4}-\d{2}-\d{2}) \| [^|]+ \| [^|]+ \| (done|partial|blocked) \| ")
SEPARATOR = re.compile(r"^---[ \t]*$", re.M)  # the line between a records file's header and its entries
# Paths such as skills/generated/reviewing-code, personas/engineer.md, or routines/morning.md,
# but not .claude/skills/... or URLs.
REFERENCE = re.compile(
    r"(?<![\w./-])(skills/(?:generated/)?[a-z0-9-]+|personas/[a-z0-9-]+\.md|routines/[a-z0-9-]+\.md)"
)

errors: list[str] = []
warnings: list[str] = []


def rel(path: Path, base: Path = ROOT) -> str:
    return path.relative_to(base).as_posix()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")  # "-sig" drops the BOM some Windows editors add


def frontmatter(path: Path) -> dict:
    """Parse the simple YAML used here: `key: value`, `key: [a, b]`, and `key: >` blocks."""
    match = re.match(r"---\n(.*?)\n---\n", read(path), re.S)
    if not match:
        errors.append(f"{rel(path)}: no frontmatter (a --- block at the very top)")
        return {}
    data: dict = {}
    lines = match.group(1).splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip() or line[0] in " \t#" or ":" not in line:
            continue
        key, _, value = (part.strip() for part in line.partition(":"))
        if value in (">", "|", ">-", "|-"):  # block scalar: join the indented lines that follow
            block = []
            while i < len(lines) and (not lines[i].strip() or lines[i][0] in " \t"):
                block.append(lines[i].strip())
                i += 1
            data[key] = " ".join(part for part in block if part)
        elif value.startswith("[") and value.endswith("]"):
            data[key] = [item.strip().strip("'\"") for item in value[1:-1].split(",") if item.strip()]
        else:
            if value[:1] not in ("'", '"') and (": " in value or " #" in value):
                warnings.append(f"{rel(path)}: quote the value of '{key}'; YAML misreads an unquoted ': ' or ' #'")
            data[key] = value.strip("'\"")
    return data


def check_skills() -> dict[str, tuple[str, str]]:
    """Map each skill's name to its folder and description: human-written first, then generated."""
    human = sorted(p for p in SKILLS.iterdir() if p.is_dir() and p != GENERATED)
    generated = sorted(p for p in GENERATED.iterdir() if p.is_dir()) if GENERATED.is_dir() else []
    skills: dict[str, tuple[str, str]] = {}
    for folder in human + generated:
        path = folder / "SKILL.md"
        if not path.exists():
            errors.append(f"{rel(folder)}/: no SKILL.md")
            continue
        meta = frontmatter(path)
        if not SKILL_NAME.match(folder.name) or len(folder.name) > 64:
            errors.append(f"{rel(folder)}/: use lowercase words joined by single hyphens, 64 characters at most")
        if meta.get("name") != folder.name:
            errors.append(f"{rel(path)}: name '{meta.get('name', '')}' doesn't match its folder '{folder.name}'")
        description = meta.get("description", "")
        if not description:
            errors.append(f"{rel(path)}: no description, so agents can't tell when to open it")
        elif len(description) > 1024:
            errors.append(f"{rel(path)}: description is over 1024 characters")
        size = len(read(path).splitlines())
        if size > MAX_LINES["skill"]:
            warnings.append(f"{rel(path)}: {size} lines; move detail into files the skill points to")
        if folder.name in skills:
            errors.append(f"{rel(folder)}/: the name '{folder.name}' is already used by {skills[folder.name][0]}/")
            continue
        skills[folder.name] = (rel(folder), description)
    return skills


def check_personas(skills: dict[str, tuple[str, str]]) -> dict[str, str]:
    personas: dict[str, str] = {}
    for path in sorted((ROOT / "personas").glob("*.md")):
        meta = frontmatter(path)
        if meta.get("name") != path.stem:
            errors.append(f"{rel(path)}: name '{meta.get('name', '')}' doesn't match the file name '{path.stem}'")
        if not meta.get("description"):
            errors.append(f"{rel(path)}: no description")
        listed = meta.get("skills", [])
        if not isinstance(listed, list):
            errors.append(f"{rel(path)}: skills must be a list, like [a, b]")
            listed = []
        for name in listed:
            if name not in skills:
                errors.append(f"{rel(path)}: lists a skill that doesn't exist: '{name}'")
        size = len(read(path).splitlines())
        if size > MAX_LINES["persona"]:
            warnings.append(f"{rel(path)}: {size} lines; personas say who, so move procedures into skills")
        personas[path.stem] = meta.get("description", "")
    return personas


def check_routines(personas: dict[str, str]) -> int:
    """Routines are standing briefs for scheduled runs, each played by one existing persona."""
    paths = sorted((ROOT / "routines").glob("*.md"))
    for path in paths:
        meta = frontmatter(path)
        if meta.get("name") != path.stem:
            errors.append(f"{rel(path)}: name '{meta.get('name', '')}' doesn't match the file name '{path.stem}'")
        if not meta.get("description"):
            errors.append(f"{rel(path)}: no description")
        if meta.get("persona") not in personas:
            errors.append(f"{rel(path)}: persona '{meta.get('persona', '')}' isn't in personas/")
        size = len(read(path).splitlines())
        if size > MAX_LINES["routine"]:
            warnings.append(f"{rel(path)}: {size} lines; move the procedure into a skill the routine points to")
    return len(paths)


def check_references() -> None:
    for path in sorted(ROOT.rglob("*.md")):
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts[:-1]):
            continue  # skip tool folders such as .git and .claude
        for target in sorted(set(REFERENCE.findall(read(path)))):
            if not (ROOT / target).exists():
                errors.append(f"{rel(path)}: points to {target}, which doesn't exist")


def check_records(repo: Path, label: str = "") -> None:
    """Check DECISIONS.md and LEDGER.md at the root of a repo: format, caps, and newest-first order."""
    where = f"{label}/" if label else ""
    decisions_path, ledger_path = repo / "DECISIONS.md", repo / "LEDGER.md"
    missing = [path.name for path in (decisions_path, ledger_path) if not path.exists()]
    if missing:
        errors.append(f"{label or 'this repo'}: no {' or '.join(missing)} at the root (see starting-a-project)")
        return

    parts = SEPARATOR.split(read(decisions_path), maxsplit=1)
    if len(parts) != 2:
        errors.append(f"{where}DECISIONS.md: no --- line between the header and the decisions")
    body = parts[-1] if len(parts) == 2 else ""
    ids = re.findall(r"^### (D-\d+)", body, re.M)
    if len(ids) > MAX_DECISIONS:
        errors.append(f"{where}DECISIONS.md: {len(ids)} entries (max {MAX_DECISIONS}); merge, promote, or retire some")
    repeated = sorted({i for i in ids if ids.count(i) > 1})
    if repeated:
        errors.append(f"{where}DECISIONS.md: IDs used more than once: {', '.join(repeated)}")
    for block in re.split(r"^(?=### )", body, flags=re.M):
        heading = block.partition("\n")[0]
        if heading.startswith("### ") and not re.search(r"^Why: \S", block, re.M):
            errors.append(f"{where}DECISIONS.md: '{heading[4:44]}' has no 'Why:' line")

    parts = SEPARATOR.split(read(ledger_path), maxsplit=1)
    entries = [line for line in parts[-1].splitlines() if line.strip()] if len(parts) == 2 else []
    if len(parts) != 2:
        errors.append(f"{where}LEDGER.md: no --- line between the header and the entries")
    above = None  # date of the entry above the current one
    for line in entries:
        match = LEDGER_ENTRY.match(line)
        if not match:
            errors.append(f"{where}LEDGER.md: doesn't match the format at the top of the file: {line[:60]}")
            continue
        if above and match.group(1) > above:
            warnings.append(f"{where}LEDGER.md: {match.group(1)} sits below {above}; newest entries go at the top")
        above = match.group(1)
    if len(entries) > MAX_LEDGER_ENTRIES:
        warnings.append(f"{where}LEDGER.md: {len(entries)} entries (max {MAX_LEDGER_ENTRIES}); time for the curator to roll it up")


def sync_agents_md(personas: dict[str, str], skills: dict[str, tuple[str, str]], fix: bool) -> None:
    path = ROOT / "AGENTS.md"
    text = read(path)
    updated = text
    lists = {
        "personas": [f"- **{name}**: {description}" for name, description in personas.items()],
        "skills": [f"- `{folder}/`: {description}" for folder, description in skills.values()],
    }
    for tag, lines in lists.items():
        marker = re.compile(rf"(<!-- BEGIN GENERATED: {tag}\b[^>]*-->)(.*?)(<!-- END GENERATED: {tag} -->)", re.S)
        if not marker.search(updated):
            errors.append(f"AGENTS.md: the generated {tag} markers are missing")
            continue
        block = "\n".join(lines)
        updated = marker.sub(lambda m: f"{m.group(1)}\n{block}\n{m.group(3)}", updated, count=1)
    if updated != text:
        if fix:
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(updated)
            print("AGENTS.md: regenerated the persona and skill lists")
        else:
            errors.append("AGENTS.md: the persona or skill list is out of date; run: python3 scripts/check.py --fix")
    size = len(updated.splitlines())
    if size > MAX_LINES["agents"]:
        warnings.append(f"AGENTS.md: {size} lines; every agent reads all of it, so trim it")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")  # never crash on a console that can't print a character
    parser = argparse.ArgumentParser(description="Validate Team-Stephen and projects' records.")
    parser.add_argument("--fix", action="store_true", help="regenerate the persona and skill lists in AGENTS.md")
    parser.add_argument("--project", type=Path, action="append", default=[], metavar="PATH",
                        help="a project repo whose root records should be checked too; repeatable")
    args = parser.parse_args()

    skills = check_skills()
    personas = check_personas(skills)
    routines = check_routines(personas)
    check_references()
    check_records(ROOT)
    sync_agents_md(personas, skills, args.fix)
    summary = f"{len(skills)} skills, {len(personas)} personas, {routines} routines"
    for project in args.project:
        if project.is_dir():
            check_records(project.resolve(), project.resolve().name)
        else:
            errors.append(f"--project: no folder at {project}")
    if args.project:
        count = len(args.project)
        summary += f", {count} project{'' if count == 1 else 's'}"

    in_ci = os.environ.get("GITHUB_ACTIONS") == "true"  # annotations show up on the pull request
    for message in warnings:
        print(f"::warning::{message}" if in_ci else f"warning: {message}")
    for message in errors:
        print(f"::error::{message}" if in_ci else f"error: {message}")
    print(f"{summary}: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
