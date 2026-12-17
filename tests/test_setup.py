"""Installer guardrails. No downloads, package installs or live helper writes."""
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

AI = Path(__file__).resolve().parents[1] / "cutout-ai"
installer = runpy.run_path(str(AI / "install.py"))
worker = runpy.run_path(str(AI / "worker.py"))


class SetupTests(unittest.TestCase):
    def invoke(self, root, mode):
        return subprocess.run([sys.executable, "-I", "-B", AI / "install.py", mode],
                              env=dict(os.environ, LOCALAPPDATA=str(root)),
                              input="n\n", text=True, capture_output=True, timeout=30)

    def test_empty_check_creates_nothing(self):
        with tempfile.TemporaryDirectory(prefix="empty account ") as temp:
            result = self.invoke(temp, "--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("No helper environment", result.stderr)
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_incomplete_environment_is_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            marker = Path(temp) / "FastWallpaperSwitcher/.venv/marker"
            marker.parent.mkdir(parents=True)
            marker.write_text("keep")
            result = self.invoke(temp, "--install")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Incomplete environment", result.stderr)
            self.assertEqual(marker.read_text(), "keep")

    def test_missing_driver(self):
        with patch("ctypes.WinDLL", side_effect=OSError):
            with self.assertRaisesRegex(SystemExit, "CUDA unavailable"):
                installer["check_cuda"]()

    def test_download_consent(self):
        with patch("builtins.input", return_value="") as prompt:
            installer["confirm_download"](False, False)
            prompt.assert_not_called()
            for flags in [(True, False), (False, True), (True, True)]:
                with self.assertRaisesRegex(SystemExit, "Cancelled"):
                    installer["confirm_download"](*flags)

    def test_local_test_cannot_redownload(self):
        with tempfile.TemporaryDirectory() as temp:
            model = Path(temp) / "bad.onnx"
            model.write_bytes(b"incomplete")
            setup = worker["setup"]
            with patch.dict(setup.__globals__, MODEL=model), patch("urllib.request.urlopen") as fetch:
                with self.assertRaisesRegex(ValueError, "Model changed"):
                    setup(allow_download=False)
                fetch.assert_not_called()
                self.assertEqual(model.read_bytes(), b"incomplete")

    def test_failed_inference_preserves_installed_worker(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "FastWallpaperSwitcher"
            root.mkdir()
            installed = root / "worker.py"
            installed.write_bytes(b"previous version")
            for name in (".venv/Scripts/python.exe", ".venv/Scripts/pythonw.exe", ".venv/pyvenv.cfg"):
                file = root / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.touch()
            main = installer["main"]
            def run(command, **kwargs):
                if "--setup" in command:
                    raise subprocess.CalledProcessError(1, command)
                return subprocess.CompletedProcess(command, 0)
            with patch.dict(os.environ, LOCALAPPDATA=temp), patch.object(sys, "argv", ["install.py", "--install"]), \
                    patch.dict(main.__globals__, check_cuda=lambda: None), patch("builtins.input", return_value="y"), \
                    patch("subprocess.run", side_effect=run):
                with self.assertRaises(subprocess.CalledProcessError):
                    main()
            self.assertEqual(installed.read_bytes(), b"previous version")
            self.assertEqual(list(root.glob("*.py")), [installed])


if __name__ == "__main__":
    unittest.main()
