"""Round-2 sealed RED regression contracts for bin/scrub-plugin-pack-literals.

Do NOT modify this file in the GREEN commit (sealed byte-identity contract).
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


class ScrubScriptR2Test(unittest.TestCase):
    def _run_hook(self, rel: str, content: str | bytes) -> subprocess.CompletedProcess[str]:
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
            if isinstance(content, bytes):
                target.write_bytes(content)
            else:
                target.write_text(content, encoding="utf-8")
            return subprocess.run(
                [bash, str(scrubber), "--hook"],
                cwd=root,
                capture_output=True,
                text=True,
                check=False,
                timeout=30,
            )

    def test_email_prefix_strip_bypass_caught_by_hook(self) -> None:
        domains = (
            "example.com.private-corp.net",
            "ollama.com.attacker.org",
            "example.company.com",
            "users.noreply.github.com.evil.test",
        )
        for domain in domains:
            addr = "leak" + "@" + domain
            with self.subTest(domain=domain):
                res = self._run_hook("docs/contact.md", f"contact: {addr}\n")
                self.assertNotEqual(0, res.returncode, res.stdout + res.stderr)
                self.assertIn("POLICY[DISALLOWED_EMAIL]", res.stdout)
                self.assertNotIn(addr, res.stdout + res.stderr)

    def test_greedy_url_strip_does_not_hide_subsequent_json_fields(self) -> None:
        model_tok = "gpt-" + "4o-2024-08-06"
        win_val = "C:\\\\" + "Users\\\\alice\\\\private"
        line = (
            '{"endpoint":"https://api.example.com/v1",'
            f'"model":"{model_tok}","key":"{win_val}"}}\n'
        )
        res = self._run_hook("config/sample.json", line)
        self.assertNotEqual(0, res.returncode, res.stdout + res.stderr)
        self.assertIn("POLICY[MODEL_VERSION_ID]", res.stdout)
        self.assertIn("POLICY[WINDOWS_PATH]", res.stdout)

    def test_hyphen_delimited_mac_caught_and_doc_hyphen_mac_allowed(self) -> None:
        bad_mac = "-".join(("52", "54", "00", "12", "34", "56"))
        doc_mac = "-".join(("00", "00", "5E", "00", "53", "01"))
        res_bad = self._run_hook("net/bad.md", f"mac={bad_mac}\n")
        self.assertNotEqual(0, res_bad.returncode, res_bad.stdout + res_bad.stderr)
        self.assertIn("POLICY[NON_RFC7042_MAC]", res_bad.stdout)
        res_ok = self._run_hook("net/ok.md", f"mac={doc_mac}\n")
        self.assertEqual(0, res_ok.returncode, res_ok.stdout + res_ok.stderr)

    def test_long_minified_line_past_4096_chars_caught(self) -> None:
        secret = "sk-" + "R" * 24
        res = self._run_hook("assets/bundle.js", ("x" * 5000) + f" token={secret}\n")
        self.assertNotEqual(0, res.returncode, res.stdout + res.stderr)
        self.assertIn("POLICY[SECRET_LITERAL]", res.stdout)
        self.assertNotIn(secret, res.stdout + res.stderr)

    def test_frontmatter_inline_dashes_do_not_bypass_license_check(self) -> None:
        res_agpl = self._run_hook(
            "skills/inline-dash/SKILL.md",
            "---\nname: inline-dash\ndescription: a --- b\nlicense: AGPL-3.0\n---\nbody\n",
        )
        self.assertNotEqual(0, res_agpl.returncode, res_agpl.stdout + res_agpl.stderr)
        self.assertIn("POLICY[LICENSE_NOT_ALLOWLISTED]", res_agpl.stdout)

        res_body = self._run_hook(
            "skills/body-license/SKILL.md",
            "---\nname: body-license\ndescription: a --- b\n---\nlicense: MIT\n",
        )
        self.assertNotEqual(0, res_body.returncode, res_body.stdout + res_body.stderr)
        self.assertIn("POLICY[LICENSE_UNDECLARED]", res_body.stdout)

    def test_binary_nul_file_and_dot_cache_skipped(self) -> None:
        priv = "jarvis" + "ai"
        self.assertEqual(
            0,
            self._run_hook(".ruff_cache/0.15.2/blob", b"\x00binary " + priv.encode()).returncode,
        )
        self.assertEqual(
            0,
            self._run_hook("bin/binary_tool", b"\x7fELF\x00" + priv.encode()).returncode,
        )

    def test_hook_output_never_echoes_secret_or_email_beside_other_hit(self) -> None:
        priv = "jarvis" + "ai"
        secret = "sk-" + "T" * 24
        email = "bob" + "@" + "private-corp.net"
        res = self._run_hook("hooks/mix.py", f"{priv} token={secret} owner={email}\n")
        self.assertNotEqual(0, res.returncode)
        combined = res.stdout + res.stderr
        self.assertNotIn(secret, combined)
        self.assertNotIn(email, combined)

    def test_multiline_pem_and_machine_paths_caught(self) -> None:
        pem = (
            "-----BEGIN " + "PRIVATE KEY-----\n"
            "MIIBfakekeybody\n"
            "-----END " + "PRIVATE KEY-----\n"
        )
        res_pem = self._run_hook("hooks/key.py", pem)
        self.assertNotEqual(0, res_pem.returncode, res_pem.stdout + res_pem.stderr)
        self.assertIn("POLICY[SECRET_LITERAL]", res_pem.stdout)
        for p in ("/ho" + "me/alice/x", "/m" + "nt/data/x", "/o" + "pt/app/x"):
            with self.subTest(path=p):
                res = self._run_hook("docs/path.md", f"root={p}\n")
                self.assertNotEqual(0, res.returncode, res.stdout + res.stderr)
                self.assertIn("POLICY[ABS_OR_LAYOUT_PATH]", res.stdout)


if __name__ == "__main__":
    unittest.main()
