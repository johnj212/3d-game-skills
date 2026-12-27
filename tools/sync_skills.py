#!/usr/bin/env python3
"""Copy shared Agent Skills into Claude Code's project skill directory."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents" / "skills"
DESTINATION = ROOT / ".claude" / "skills"


def skill_files(directory: Path) -> dict[Path, Path]:
    return {
        path.relative_to(directory): path
        for path in directory.rglob("SKILL.md")
        if path.is_file()
    }


def check_mirror() -> bool:
    source_files = skill_files(SOURCE)
    mirror_files = skill_files(DESTINATION)
    problems: list[str] = []
    for relative in sorted(source_files.keys() | mirror_files.keys()):
        source = source_files.get(relative)
        mirror = mirror_files.get(relative)
        if source is None:
            problems.append(f"stale Claude skill: {relative}")
        elif mirror is None:
            problems.append(f"missing Claude skill: {relative}")
        elif source.read_bytes() != mirror.read_bytes():
            problems.append(f"out-of-sync Claude skill: {relative}")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return False
    print(f"Claude skill mirror is in sync ({len(source_files)} skills).")
    return True


def sync_mirror() -> None:
    source_files = skill_files(SOURCE)
    if not source_files:
        raise FileNotFoundError(f"no SKILL.md files found under {SOURCE}")
    for relative, source in source_files.items():
        destination = DESTINATION / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    print(f"Copied {len(source_files)} skills from .agents/skills to .claude/skills.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="report missing, stale, or different Claude mirror files without writing",
    )
    args = parser.parse_args()
    if args.check:
        return 0 if check_mirror() else 1
    sync_mirror()
    return 0


if __name__ == "__main__":
    sys.exit(main())
