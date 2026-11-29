"""Every native and adopted extension lane reaches one local contract artifact."""

from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LANES = ("", "i18n/de", "i18n/es", "i18n/fr", "i18n/hi", "i18n/pt-BR", "i18n/zh-CN")
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _step(document: Path, number: int) -> str:
    """Return one numbered Markdown step without depending on translated prose."""
    lines = document.read_text(encoding="utf-8").splitlines()
    prefix = f"{number}. "
    start = next((index for index, line in enumerate(lines) if line.startswith(prefix)), None)
    if start is None:
        raise AssertionError(f"{document}: missing numbered step {number}")
    end = next(
        (index for index in range(start + 1, len(lines)) if re.match(r"^\d+\. ", lines[index])),
        len(lines),
    )
    return "\n".join(lines[start:end])


def _resolved_markdown_targets(document: Path, text: str) -> set[Path]:
    targets: set[Path] = set()
    for raw in MARKDOWN_LINK.findall(text):
        target = raw.split("#", 1)[0]
        if not target or re.match(r"[a-z]+:|/|~", target):
            continue
        targets.add((document.parent / target).resolve())
    return targets


class ExtensionAlignmentRoutesTest(unittest.TestCase):
    def test_native_and_adoption_routes_share_each_lane_local_contract(self) -> None:
        canonical = ROOT / "skills/absorb/references/extension-contract.md"
        canonical_bytes = canonical.read_bytes()

        for lane in LANES:
            skills = ROOT / lane / "skills" if lane else ROOT / "skills"
            build_flow = skills / "backs-build-flow/SKILL.md"
            absorb = skills / "absorb/SKILL.md"
            contract = skills / "absorb/references/extension-contract.md"
            label = lane or "en"

            with self.subTest(lane=label, route="reference-parity"):
                self.assertEqual(canonical_bytes, contract.read_bytes())

            with self.subTest(lane=label, route="native-build-flow"):
                targets = _resolved_markdown_targets(
                    build_flow, build_flow.read_text(encoding="utf-8")
                )
                self.assertIn(contract.resolve(), targets)

            with self.subTest(lane=label, route="adoption-absorb-step-5"):
                targets = _resolved_markdown_targets(absorb, _step(absorb, 5))
                self.assertIn(
                    contract.resolve(),
                    targets,
                    f"{absorb.relative_to(ROOT)} step 5 bypasses the extension contract",
                )


if __name__ == "__main__":
    unittest.main()
