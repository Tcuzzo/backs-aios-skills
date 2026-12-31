"""Round-4 sealed RED regression contracts for scrubber SIGPIPE and full-line MAC scan.

Do NOT modify this file in the GREEN commit (sealed byte-identity contract).
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tests"))


class ScrubSigpipeAndFullLineR4Test(unittest.TestCase):
    def _run_hook(self, rel: str, content: str) -> subprocess.CompletedProcess[str]:
        bash = shutil.which("bash")
        if not bash:
            self.skipTest("bash not available")
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            (root / "bin").mkdir()
            scrubber = root / "bin" / "scrub-plugin-pack-literals"
            shutil.copyfile(REPO_ROOT / "bin" / "scrub-plugin-pack-literals", scrubber)
            target = root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            return subprocess.run(
                [bash, str(scrubber), "--hook"],
                cwd=root,
                capture_output=True,
                text=True,
                check=False,
                timeout=30,
            )

    def test_large_file_sed_grep_pipe_does_not_drop_hit_on_sigpipe(self) -> None:
        padding = ("padding line with harmless prose for pipe buffer fill\n") * 5000
        path_leak = "/ho" + "me/alice/work"
        model_leak = "gpt-" + "4o-2024-08-06"
        res_path = self._run_hook("docs/big_path.md", f"root={path_leak}\n{padding}")
        self.assertNotEqual(0, res_path.returncode, res_path.stdout + res_path.stderr)
        self.assertIn("POLICY[ABS_OR_LAYOUT_PATH]", res_path.stdout)

        res_model = self._run_hook("docs/big_model.md", f"use {model_leak}\n{padding}")
        self.assertNotEqual(0, res_model.returncode, res_model.stdout + res_model.stderr)
        self.assertIn("POLICY[MODEL_VERSION_ID]", res_model.stdout)

    def test_mac_after_column_80_caught_in_public_hygiene(self) -> None:
        import test_public_hygiene as ph

        bad_mac = ":".join(("52", "54", "00", "12", "34", "56"))
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            (root / "wide.md").write_text(("a" * 100) + f" mac={bad_mac}\n", encoding="utf-8")
            with mock.patch.dict(
                ph.__dict__,
                {"REPO_ROOT": root, "_tracked_files": lambda: ["wide.md"]},
            ):
                with self.assertRaises(AssertionError):
                    ph.PublicHygieneTest().test_no_real_device_macs_in_tracked_files()


if __name__ == "__main__":
    unittest.main()
