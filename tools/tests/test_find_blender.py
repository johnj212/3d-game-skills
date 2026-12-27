import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from subprocess import CompletedProcess
from unittest.mock import patch

from tools.find_blender import candidate_paths, find_blender, main


class BlenderDiscoveryTests(unittest.TestCase):
    def test_macos_bundle_is_checked_even_when_blender_is_not_on_path(self):
        paths = candidate_paths(
            environment={},
            system_name="Darwin",
            home=Path("/Users/example"),
            which=lambda _name: None,
        )
        self.assertIn(
            Path("/Applications/Blender.app/Contents/MacOS/Blender"),
            paths,
        )
        self.assertIn(
            Path("/Users/example/Applications/Blender.app/Contents/MacOS/Blender"),
            paths,
        )

    def test_windows_versioned_install_location_is_checked(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            executable = (
                root / "Blender Foundation" / "Blender 5.3" / "blender.exe"
            )
            executable.parent.mkdir(parents=True)
            executable.touch()
            paths = candidate_paths(
                environment={"ProgramFiles": str(root)},
                system_name="Windows",
                home=root,
                which=lambda _name: None,
            )
        self.assertIn(executable, paths)

    def test_explicit_path_with_spaces_is_probed_without_shell_parsing(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            executable = Path(temp_dir) / "Blender App" / "Blender"
            executable.parent.mkdir()
            executable.touch()
            completed = CompletedProcess(
                [str(executable), "--version"],
                0,
                stdout="Blender 5.3.1\n",
                stderr="",
            )
            with patch("tools.find_blender.subprocess.run", return_value=completed) as run:
                found, version, _, _ = find_blender(
                    environment={"BLENDER_EXECUTABLE": str(executable)},
                    system_name="Darwin",
                    home=Path(temp_dir),
                    which=lambda _name: None,
                )
        self.assertEqual(found, executable)
        self.assertEqual(version, "Blender 5.3.1")
        self.assertEqual(run.call_args.args[0], [str(executable), "--version"])

    def test_missing_installation_offers_next_steps_without_installing(self):
        output = io.StringIO()
        with patch(
            "tools.find_blender.find_blender",
            return_value=(None, None, [], []),
        ):
            with redirect_stdout(output):
                result = main([])
        self.assertEqual(result, 1)
        self.assertIn("https://www.blender.org/download/", output.getvalue())
        self.assertIn("BLENDER_EXECUTABLE", output.getvalue())
        self.assertIn("Do not install without approval", output.getvalue())


if __name__ == "__main__":
    unittest.main()
