#!/usr/bin/env python3
"""Run the starter kit's tests, skill mirror check, and Python syntax checks."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON_FILES = sorted((ROOT / "tools").rglob("*.py"))
CHECKS = [
    (
        "Unit tests",
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "tools/tests",
            "-t",
            ".",
        ],
    ),
    (
        "Shared skill mirror",
        [sys.executable, "tools/sync_skills.py", "--check"],
    ),
    (
        "Python syntax",
        [sys.executable, "-m", "py_compile"]
        + [str(path.relative_to(ROOT)) for path in PYTHON_FILES],
    ),
]


def main() -> int:
    for label, command in CHECKS:
        print(f"== {label} ==", flush=True)
        result = subprocess.run(command, cwd=ROOT, check=False)
        if result.returncode:
            print(f"{label} failed with exit code {result.returncode}", file=sys.stderr)
            return result.returncode
    print("Starter checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
