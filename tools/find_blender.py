#!/usr/bin/env python3
"""Find and verify Blender without assuming it is available on PATH."""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Callable, Mapping, Sequence

DOWNLOAD_URL = "https://www.blender.org/download/"
MACOS_EXECUTABLE = Path("Blender.app/Contents/MacOS/Blender")


def _environment_value(environment: Mapping[str, str], name: str) -> str | None:
    target = name.casefold()
    return next(
        (value for key, value in environment.items() if key.casefold() == target),
        None,
    )


def candidate_paths(
    environment: Mapping[str, str] | None = None,
    system_name: str | None = None,
    home: Path | None = None,
    which: Callable[[str], str | None] | None = None,
) -> list[Path]:
    """Return likely executable paths, preferring an explicit user override."""
    env = os.environ if environment is None else environment
    system = platform.system() if system_name is None else system_name
    user_home = Path.home() if home is None else home

    override = _environment_value(env, "BLENDER_EXECUTABLE")
    if override:
        return [Path(override).expanduser()]

    find_on_path = shutil.which if which is None else which
    executable_name = "blender.exe" if system == "Windows" else "blender"
    found_on_path = find_on_path(executable_name)
    paths: list[Path] = []
    seen: set[str] = set()

    def add(path: Path) -> None:
        key = os.path.normcase(str(path))
        if key not in seen:
            seen.add(key)
            paths.append(path)

    if found_on_path:
        add(Path(found_on_path))

    if system == "Darwin":
        for root in (Path("/Applications"), user_home / "Applications"):
            add(root / MACOS_EXECUTABLE)
            for match in sorted(root.glob("Blender*.app/Contents/MacOS/Blender")):
                add(match)
        add(Path("/opt/homebrew/bin/blender"))
        add(Path("/usr/local/bin/blender"))
    elif system == "Windows":
        for key in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
            root = _environment_value(env, key)
            if root:
                for match in sorted(
                    (Path(root) / "Blender Foundation").glob("Blender*/blender.exe")
                ):
                    add(match)
    elif system == "Linux":
        for path in (
            Path("/usr/bin/blender"),
            Path("/usr/local/bin/blender"),
            Path("/snap/bin/blender"),
            user_home / ".local/bin/blender",
        ):
            add(path)

    return paths


def find_blender(
    environment: Mapping[str, str] | None = None,
    system_name: str | None = None,
    home: Path | None = None,
    which: Callable[[str], str | None] | None = None,
) -> tuple[Path | None, str | None, list[Path], list[str]]:
    """Find an executable that responds successfully to ``--version``."""
    candidates = candidate_paths(environment, system_name, home, which)
    errors: list[str] = []
    for candidate in candidates:
        if not candidate.is_file():
            errors.append(f"{candidate}: not found")
            continue
        try:
            result = subprocess.run(
                [str(candidate), "--version"],
                check=False,
                capture_output=True,
                text=True,
                timeout=10,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            errors.append(f"{candidate}: {error}")
            continue

        version = next(
            (
                line.strip()
                for line in result.stdout.splitlines()
                if line.strip().startswith("Blender ")
            ),
            None,
        )
        if result.returncode == 0 and version:
            return candidate, version, candidates, errors
        errors.append(
            f"{candidate}: --version exited {result.returncode}"
            if result.returncode
            else f"{candidate}: --version did not report a Blender version"
        )

    return None, None, candidates, errors


def main(argv: Sequence[str] | None = None) -> int:
    argparse.ArgumentParser(description=__doc__).parse_args(argv)
    executable, version, candidates, errors = find_blender()
    if executable is not None and version is not None:
        print(f"Found {version}")
        print(f"Executable: {executable}")
        print(f'Example: "{executable}" --background --python tools/blender/build_asset.py')
        return 0

    print("Blender was not found or could not be run.")
    if candidates:
        print("Checked:")
        for candidate in candidates:
            print(f"  {candidate}")
    for error in errors:
        print(f"  {error}")
    print(f"Install options: {DOWNLOAD_URL}")
    print("If Blender is already installed, set BLENDER_EXECUTABLE to its executable path.")
    print("macOS example: /Applications/Blender.app/Contents/MacOS/Blender")
    print(r"Windows example: C:\Program Files\Blender Foundation\Blender <version>\blender.exe")
    print(
        "Do not install without approval or silently skip a required Blender asset workflow; "
        "report the blocker and ask before choosing an alternative."
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
