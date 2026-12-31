"""Public-repo hygiene guard (BACKS invariants 21 + 26, generic shapes only).

Two rules, enforced loudly so a leak fails CI instead of shipping:

21. No model-authorship trailers on commits (Co-Authored-By: <model>,
    Generated-with-<model> footers), and no model-credit lines in files.
26. No real PII/topology in tracked content or commit metadata: real
    emails, private IPs, real home paths, phone numbers, model-credit
    trailers. This file deliberately carries NO real literals — patterns
    are generic shapes plus allowlisted public/test identities, mirroring
    the shared-primitive design (env/literal-free guards).

Self-exclusion: this test file contains pattern strings, so it is exempt
from the content scan (a guard that greps itself lies).
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import unittest
import tempfile
from unittest import mock
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
# Guard tests plant offender literals by design (assert-not-present checks);
# a guard that greps another guard's planted offenders lies, so the known
# guard files are named here. A NEW guard test planting offenders must join
# this set explicitly — that is the friction that keeps the audit honest.
_SELF = "tests/test_public_hygiene.py"
_GUARD_TESTS = {
    _SELF,
    "tests/test_public_hygiene_r2.py",
    "tests/test_provider_public_safety.py",
    "tests/test_pack_sync_privacy.py",
    # bin/scrub-plugin-pack-literals IS a guard: its body contains the
    # literal targets it scrubs for as sed patterns and a diagnostic
    # grep. Exempting it from the path scan is the same self-exclusion
    # logic the test already applies to itself: a guard that greps its
    # own planted offenders lies.
    "bin/scrub-plugin-pack-literals",
}
_ALLOWED_PUBLIC_LICENSES = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC"}
_PRIVATE_ID = re.compile(
    r"\b(?:jarvisai|backs_deploy|backs_scratch|backs_coordination|dude_4080|console_4090|gaming_5070)\b",
    re.I,
)
_SECRET = re.compile(
    r"(?:sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|glpat-[A-Za-z0-9_-]{16,}|"
    r"xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{12,}|"
    r"Bearer\s+[A-Za-z0-9._-]{16,}|"
    r"eyJ[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}|"
    r"-----BEGIN [^-\n]{0,50}-----)"
)
_TRADEMARK = re.compile(r"\brub" + r"ik['’]?s?\b", re.I)

# Earlier public commits have legacy model trailers. Enforce from the last
# published main (2026-11-03) forward; the previous base left the lineage in a
# history rewrite. GitHub's signed Dependabot coauthor is a bot, not a model.
_TRAILER_POLICY_BASE = "4a411877f26552ad9a2a3a6ceeb46d5372d55fb0"
# This model trailer was already present in upstream commit ce379d2 before
# this release. Bind the exception to both its immutable commit and line.
_LEGACY_MODEL_TRAILER = {
    "ce379d2b5dd978cb8cccc00c3fcba617ac4faca6":
        "1781435c0efcef657ee30b56b5038f6d4e99d6ac045cce3dd7ac8d9155168652",
}

# Generic shapes only — never a real literal.
_PRIVATE_IP = re.compile(
    r"\b(192\.168\.\d+\.\d+|10\.\d+\.\d+\.\d+|"
    r"172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b"
)
# First char after the slash must be a word char, so prose shapes like
# "/mnt/..." or "/opt/..." in documentation do not false-fire.
_URL_RE = re.compile(r"""https?://[^\s"'<>()\[\]{},;]+""")
_HOME_PATH = re.compile(r"(/home/[A-Za-z][\w.-]*|/mnt/[\w-][\w.-]*|/opt/[A-Za-z][\w.-]*)")
# Hardware (MAC) addresses identify real devices on someone's home network.
# Only the RFC 7042 documentation range 00:00:5E:00:53:xx (colon or hyphen) is allowed.
_MAC = re.compile(
    r"(?<![0-9A-Fa-f:-])(?:[0-9A-Fa-f]{2}(?P<sep>[:-]))(?:[0-9A-Fa-f]{2}(?P=sep)){4}[0-9A-Fa-f]{2}(?![0-9A-Fa-f:-])"
)
_DOC_MAC = re.compile(
    r"00(?P<sep>[:-])00(?P=sep)5[Ee](?P=sep)00(?P=sep)53(?P=sep)[0-9A-Fa-f]{2}"
)
# A placeholder root followed by concrete directory names still publishes the
# operator's private layout; the whole root must be one placeholder.
_PLACEHOLDER_TAIL = re.compile(r"<placeholder-mount>/[A-Za-z_]")
_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
_COAUTHOR = re.compile(r"Co-Authored-By:\s*", re.I)
_DEPENDABOT_COAUTHOR = re.compile(
    r"Co-Authored-By:\s*dependabot\[bot\] <\d+\+dependabot\[bot\]@users\.noreply\.github\.com>", re.I
)
_GENERATED_WITH = re.compile(r"Generated with\s+\[?[A-Za-z]", re.I)

# Public, test-only, or bot identities that are allowed to appear.
_ALLOWED_EMAIL_EXACT = {"noreply@github.com", "noreply@anthropic.com"}

# The operator reapproved one legacy school identity for public GitHub commit
# metadata on 2026-09-25. Keep only its exact fingerprint here rather than
# duplicating the address in source. This is not a domain-wide exception and
# does not apply to tracked file contents. Prefer GitHub noreply for new commits
# whenever the publishing client supports choosing the identity.
_APPROVED_COMMIT_EMAIL_SHA256 = {
    "2eef99602960f76ffa6972bbe188baad0da6a42b0110137c0f04ca7bb0135d5e",
}

_ALLOWED_EMAIL_DOMAINS = frozenset({
    "example.com",
    "example.org",
    "users.noreply.github.com",
    "noreply.github.com",
    "backs.local",
    "ollama.com",  # documented cloud endpoint + test fixtures
})
_FM_FENCE = re.compile(r"^---\s*$")


def _is_allowed_email(addr: str) -> bool:
    lowered = addr.lower()
    if lowered in _ALLOWED_EMAIL_EXACT:
        return True
    domain = lowered.rsplit("@", 1)[-1]
    return domain in _ALLOWED_EMAIL_DOMAINS or domain.endswith(".invalid")


def _extract_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if not lines or not _FM_FENCE.match(lines[0]):
        return ""
    for idx in range(1, len(lines)):
        if _FM_FENCE.match(lines[idx]):
            return "\n".join(lines[1:idx])
    return ""
_TEXT_EXT = {
    ".md", ".py", ".sh", ".ps1", ".json", ".yaml", ".yml", ".txt", ".cff", ".js",
    ".mjs", ".ts", ".tsx", ".toml", ".cfg", ".ini", ".rst", ".html", ".css", ".svg",
    ""  # empty ext = shell scripts
}


def _tracked_files() -> list[str]:
    out = subprocess.run(
        ["git", "ls-files", "-z"], cwd=REPO_ROOT, capture_output=True, check=True
    ).stdout
    return [p for p in out.decode().split("\0") if p]


def _git_log(fmt: str, max_n: int = 200) -> str:
    return subprocess.run(
        ["git", "log", f"--format={fmt}", f"-n{max_n}"],
        cwd=REPO_ROOT,
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8", "replace")


def _skill_license_error(rel: str) -> str | None:
    p = REPO_ROOT / rel
    if not p.is_file() or p.is_symlink():
        return None
    text = p.read_text(encoding="utf-8", errors="replace")
    fm = _extract_frontmatter(text)
    match = re.search(r"^license:\s*(.+)$", fm, re.M)
    if not match:
        return f"{rel}: UNDECLARED"
    lic = match.group(1).strip().strip('"').strip("'")
    if lic not in _ALLOWED_PUBLIC_LICENSES:
        return f"{rel}: {lic}"
    return None


def _iter_scanned_lines():
    for rel in _tracked_files():
        if rel in _GUARD_TESTS or Path(rel).suffix not in _TEXT_EXT:
            continue
        p = REPO_ROOT / rel
        if not p.is_file() or p.is_symlink():
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            yield rel, i, line


def _is_disallowed_commit_email(addr: str) -> bool:
    if not addr or _is_allowed_email(addr):
        return False
    return hashlib.sha256(addr.encode("utf-8")).hexdigest() not in _APPROVED_COMMIT_EMAIL_SHA256


class PublicHygieneTest(unittest.TestCase):
    def _violations(self, pattern: re.Pattern[str]) -> list[str]:
        return [
            f"{rel}:{i}: {line.strip()[:80]}"
            for rel, i, line in _iter_scanned_lines()
            if pattern.search(line)
        ]

    def test_no_private_ips_in_tracked_files(self) -> None:
        bad = self._violations(_PRIVATE_IP)
        self.assertEqual(
            [], bad, "private IP literals found in tracked files:\n" + "\n".join(bad[:20])
        )

    def test_no_real_home_paths_in_tracked_files(self) -> None:
        bad = [
            f"{rel}:{i}: {line.strip()[:80]}"
            for rel, i, line in _iter_scanned_lines()
            if _HOME_PATH.search(_URL_RE.sub("", line))
        ]
        self.assertEqual(
            [], bad, "real machine paths found in tracked files:\n" + "\n".join(bad[:20])
        )

    def test_no_real_device_macs_in_tracked_files(self) -> None:
        bad = [
            f"{rel}:{i}: {line.strip()[:80]}"
            for rel, i, line in _iter_scanned_lines()
            if any(not _DOC_MAC.fullmatch(m.group(0)) for m in _MAC.finditer(line))
        ]
        self.assertEqual(
            [], bad, "device hardware (MAC) addresses found in tracked files:\n" + "\n".join(bad[:20])
        )

    def test_no_private_layout_after_placeholder_root(self) -> None:
        bad = self._violations(_PLACEHOLDER_TAIL)
        self.assertEqual(
            [], bad, "private directory names after a placeholder root:\n" + "\n".join(bad[:20])
        )

    def test_no_private_identifiers_in_tracked_files(self) -> None:
        bad = self._violations(_PRIVATE_ID)
        self.assertEqual(
            [], bad, "private runtime identifiers found in tracked files:\n" + "\n".join(bad[:20])
        )

    def test_no_secrets_in_tracked_files(self) -> None:
        bad = self._violations(_SECRET)
        self.assertEqual(
            [], bad, "secret literals found in tracked files:\n" + "\n".join(bad[:20])
        )

    def test_no_commercial_puzzle_trademark_in_tracked_files(self) -> None:
        bad = self._violations(_TRADEMARK)
        self.assertEqual(
            [], bad, "restricted commercial trademark found in tracked files:\n" + "\n".join(bad[:20])
        )

    def test_all_skills_declare_allowlisted_license(self) -> None:
        bad = [
            err
            for rel in _tracked_files()
            if (rel == "SKILL.md" or rel.endswith("/SKILL.md")) and (err := _skill_license_error(rel))
        ]
        self.assertEqual(
            [], bad, "non-allowlisted or missing SKILL.md license:\n" + "\n".join(bad[:30])
        )

    def test_third_party_notices_present_with_trademark_footer(self) -> None:
        notices = REPO_ROOT / "THIRD_PARTY_NOTICES.md"
        self.assertTrue(notices.is_file(), "THIRD_PARTY_NOTICES.md must exist")
        text = notices.read_text(encoding="utf-8")
        self.assertIn("trademarks of their respective owners", text.lower())
        self.assertIn("no endorsement implied", text.lower())
        self.assertIsNone(_TRADEMARK.search(text))

    def test_no_real_emails_in_tracked_files(self) -> None:
        bad = [
            f"{rel}:{i}: {addr}"
            for rel, i, line in _iter_scanned_lines()
            for addr in _EMAIL.findall(line)
            if not _is_allowed_email(addr)
        ]
        self.assertEqual(
            [], bad, "real email addresses found in tracked files:\n" + "\n".join(bad[:20])
        )

    def test_trailer_policy_base_is_in_published_lineage(self) -> None:
        # A base outside HEAD's history makes rev-list scan everything, so the
        # guard either errors or flags already-published commits instead of new ones.
        result = subprocess.run(
            ["git", "merge-base", "--is-ancestor", _TRAILER_POLICY_BASE, "HEAD"],
            cwd=REPO_ROOT, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(
            0, result.returncode,
            f"trailer policy base {_TRAILER_POLICY_BASE[:12]} is not an ancestor of HEAD",
        )

    def test_no_model_coauthor_trailers_in_history(self) -> None:
        commits = subprocess.run(
            ["git", "rev-list", f"{_TRAILER_POLICY_BASE}..HEAD"],
            cwd=REPO_ROOT, capture_output=True, text=True, check=True,
        ).stdout.splitlines()
        bad = []
        for commit in commits:
            body = subprocess.run(
                ["git", "show", "-s", "--format=%B", commit],
                cwd=REPO_ROOT, capture_output=True, text=True, check=True,
            ).stdout
            for line in body.splitlines():
                if _GENERATED_WITH.search(line):
                    bad.append(f"{commit[:8]}: {line}")
                elif _COAUTHOR.match(line):
                    digest = hashlib.sha256(line.encode()).hexdigest()
                    if _LEGACY_MODEL_TRAILER.get(commit) == digest:
                        continue
                    if _DEPENDABOT_COAUTHOR.fullmatch(line):
                        continue
                    bad.append(f"{commit[:8]}: {line}")
        self.assertEqual(
            [], bad, "new model-authorship trailer entered history:\n" + "\n".join(bad[:20])
        )

    def test_commit_identities_use_public_safe_emails(self) -> None:
        pairs = [ln for ln in _git_log("%ae|%ce").splitlines() if ln.strip() and ln != "|"]
        bad = [ln for ln in pairs for addr in ln.split("|") if _is_disallowed_commit_email(addr)]
        self.assertEqual(
            [], bad, "non-public commit author/committer emails:\n" + "\n".join(sorted(set(bad)))
        )


class CommitIdentityApprovalTest(unittest.TestCase):
    """Approval applies to one exact metadata identity, never a whole domain."""

    def setUp(self) -> None:
        self.approved = "operator@school.test"
        digest = hashlib.sha256(self.approved.encode("utf-8")).hexdigest()
        patch = mock.patch.dict(globals(), {"_APPROVED_COMMIT_EMAIL_SHA256": {digest}})
        patch.start()
        self.addCleanup(patch.stop)

    def check_history(self, author: str, committer: str) -> None:
        with mock.patch.dict(globals(), {"_git_log": lambda *args: author + "|" + committer}):
            PublicHygieneTest().test_commit_identities_use_public_safe_emails()

    def test_exact_approved_account_passes_for_author_and_committer(self) -> None:
        for author, committer in ((self.approved, self.approved),
                                  (self.approved, "noreply@github.com"),
                                  ("noreply@github.com", self.approved)):
            with self.subTest(position=(author == self.approved, committer == self.approved)):
                self.check_history(author, committer)

    def test_other_school_outlook_and_lookalike_identities_still_fail(self) -> None:
        for other in ("someone@school.test", "operator@school.edu", "operator@outlook.com",
                      self.approved + ".attacker.test", "prefix-" + self.approved):
            for author, committer in ((other, self.approved), (self.approved, other)):
                with self.subTest(position=(author == other, committer == other)):
                    with self.assertRaises(AssertionError):
                        self.check_history(author, committer)

    def test_commit_exception_does_not_allow_an_address_in_tracked_content(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            (root / "fixture.txt").write_text(self.approved, encoding="utf-8")
            with mock.patch.dict(globals(), {
                "REPO_ROOT": root, "_tracked_files": lambda: ["fixture.txt"],
            }):
                with self.assertRaises(AssertionError):
                    PublicHygieneTest().test_no_real_emails_in_tracked_files()


class ScrubScriptCoverageTest(unittest.TestCase):
    """Verify bin/scrub-plugin-pack-literals --hook scans all dirs, code exts, and classes."""

    def _run_hook(self, rel: str, content: str) -> subprocess.CompletedProcess[str]:
        import shutil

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

    def test_catches_expanded_classes_across_code_and_doc_paths(self) -> None:
        mac = ":".join(("52", "54", "00", "12", "34", "56"))
        email = "person" + "@" + "private-domain.net"
        secret = "sk-" + "Z" * 24
        model_id = "gpt-" + "4o"
        mark = "Rub" + "ik's"
        priv_id = "jarvis" + "ai"
        cases = (
            ("hooks/check.py", f"x = '{priv_id}'\n"),
            ("scripts/check.ps1", f"Write-Host '{mac}'\n"),
            ("bin/sample.js", f"// {email}\n"),
            ("README.md", f"token={secret}\n"),
            ("plays/demo.md", f"use {model_id}\n"),
            ("skills/demo/SKILL.md", f"---\nname: demo\nlicense: MIT\n---\n{mark}\n"),
            ("skills/demo/SKILL.md", "---\nname: demo\n---\nbody\n"),
            ("skills/demo/SKILL.md", "---\nname: demo\nlicense: AGPL-3.0\n---\nbody\n"),
        )
        for rel, content in cases:
            with self.subTest(rel=rel, head=content.splitlines()[0]):
                res = self._run_hook(rel, content)
                self.assertNotEqual(0, res.returncode, f"expected hook failure for {rel}")
                self.assertNotIn(secret, res.stdout + res.stderr)
                self.assertNotIn(email, res.stdout + res.stderr)

    def test_clean_pack_passes_hook(self) -> None:
        doc_mac = ":".join(("00", "00", "5E", "00", "53", "01"))
        allowed_email = "noreply" + "@" + "github.com"
        content = (
            "---\nname: demo\nlicense: MIT\n---\n"
            f"example mac {doc_mac}, email {allowed_email}, env BACKS_DEPLOY_ROOT\n"
        )
        res = self._run_hook("skills/demo/SKILL.md", content)
        self.assertEqual(0, res.returncode, res.stdout + res.stderr)


if __name__ == "__main__":
    unittest.main()
