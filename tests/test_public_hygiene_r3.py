"""Round-3 sealed RED regression contracts for scrubber & test_public_hygiene.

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


class ScrubScriptR3Test(unittest.TestCase):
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

    def test_adjacent_rfc7042_doc_macs_pass(self) -> None:
        mac1 = ":".join(("00", "00", "5E", "00", "53", "01"))
        mac2 = ":".join(("00", "00", "5E", "00", "53", "02"))
        for sep in (" ", ","):
            with self.subTest(sep=sep):
                res = self._run_hook("net/doc.md", f"macs={mac1}{sep}{mac2}\n")
                self.assertEqual(0, res.returncode, res.stdout + res.stderr)

    def test_url_containing_opt_path_does_not_false_positive(self) -> None:
        res = self._run_hook("docs/links.md", "See https://example.com/opt/guide\n")
        self.assertEqual(0, res.returncode, res.stdout + res.stderr)

    def test_unclosed_frontmatter_and_root_skill_md_checked(self) -> None:
        res_unclosed = self._run_hook(
            "skills/demo/SKILL.md",
            "---\nname: demo\nlicense: MIT\nbody without close\n",
        )
        self.assertNotEqual(0, res_unclosed.returncode, res_unclosed.stdout + res_unclosed.stderr)
        self.assertIn("POLICY[LICENSE_UNDECLARED]", res_unclosed.stdout)

        res_root = self._run_hook("SKILL.md", "---\nname: root\n---\nbody\n")
        self.assertNotEqual(0, res_root.returncode, res_root.stdout + res_root.stderr)
        self.assertIn("POLICY[LICENSE_UNDECLARED]", res_root.stdout)


class PublicHygieneSiblingR3Test(unittest.TestCase):
    def test_exact_email_domain_matching_rejects_lookalikes(self) -> None:
        import test_public_hygiene as ph

        lookalikes = (
            "notexample.com",
            "evil-ollama.com",
            "attacker.example.com",
            "evilbacks.local",
        )
        for domain in lookalikes:
            addr = "leak" + "@" + domain
            with self.subTest(domain=domain):
                with tempfile.TemporaryDirectory() as raw:
                    root = Path(raw)
                    (root / "fixture.txt").write_text(f"mail={addr}\n", encoding="utf-8")
                    with mock.patch.dict(
                        ph.__dict__,
                        {"REPO_ROOT": root, "_tracked_files": lambda: ["fixture.txt"]},
                    ):
                        with self.assertRaises(AssertionError):
                            ph.PublicHygieneTest().test_no_real_emails_in_tracked_files()

    def test_hyphen_mac_and_line_anchored_frontmatter_in_public_hygiene(self) -> None:
        import test_public_hygiene as ph

        bad_mac = "-".join(("52", "54", "00", "12", "34", "56"))
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            (root / "mac.md").write_text(f"mac={bad_mac}\n", encoding="utf-8")
            (root / "skills" / "unclosed").mkdir(parents=True)
            (root / "skills" / "unclosed" / "SKILL.md").write_text(
                "---\nname: unclosed\nlicense: MIT\nno closing fence\n",
                encoding="utf-8",
            )
            (root / "skills" / "inline").mkdir(parents=True)
            (root / "skills" / "inline" / "SKILL.md").write_text(
                "---\nname: inline\ndescription: a --- b\nlicense: AGPL-3.0\n---\nbody\n",
                encoding="utf-8",
            )
            with mock.patch.dict(
                ph.__dict__,
                {
                    "REPO_ROOT": root,
                    "_tracked_files": lambda: [
                        "mac.md",
                        "skills/unclosed/SKILL.md",
                        "skills/inline/SKILL.md",
                    ],
                },
            ):
                with self.assertRaises(AssertionError):
                    ph.PublicHygieneTest().test_no_real_device_macs_in_tracked_files()
                err_unclosed = ph._skill_license_error("skills/unclosed/SKILL.md")
                err_inline = ph._skill_license_error("skills/inline/SKILL.md")
                self.assertEqual("skills/unclosed/SKILL.md: UNDECLARED", err_unclosed)
                self.assertEqual("skills/inline/SKILL.md: AGPL-3.0", err_inline)


if __name__ == "__main__":
    unittest.main()
