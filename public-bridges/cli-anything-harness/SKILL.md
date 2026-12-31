---
name: cli-anything-harness
description: "Structured 7-phase process for acquiring external software capability through agent-native CLI harnesses and validated skill packs instead of fragile GUI automation or ad-hoc wrappers."
license: MIT
effort: light
convention_refs:
  - harnessing
  - code-mode
tags:
  - cli
  - external-tools
  - acquisition
  - harness
  - skill-pack
---

# CLI-Anything Harness Coach

**Effort:** light — turns an external tool or application into a tested,
agent-native CLI contract wrapped in a portable skill.

Use this discipline when an agent needs real external software capability
rather than chat-only advice or brittle screen clicking.

## When to Run

- A workflow requires repeatable control over an open-source or desktop tool
  through structured CLI flags and JSON output.
- An existing CLI harness package can satisfy a capability gap after license
  and security checks.

## Seven-Phase Process

1. **Gap check.** Confirm no existing installed tool or native skill already
   solves the problem.
2. **License and security screen.** Verify the upstream license is compatible
   with your target pack (keep copyleft tools clearly fenced outside MIT
   distributions) and check for credential or egress risks.
3. **Interface design.** Define deterministic subcommands, strict argument
   validation, exit codes, and machine-readable `--json` output.
4. **Minimal harness build.** Wrap the external binary in a thin, zero-stub
   adapter with explicit timeouts and bounded output sizes.
5. **Real-artifact verification.** Run end-to-end smoke checks against real
   sample files and confirm output bytes, exit codes, and failure diagnostics.
6. **Skill packaging.** Author a clean, license-tagged `SKILL.md` documenting
   activation criteria, commands, hard rules, and error handling.
7. **Notice and registry update.** Record upstream credits, source URL, and
   license SPDX in `THIRD_PARTY_NOTICES.md`.

## Hard Rules

- Never bundle AGPL/GPL or proprietary upstream code inside an MIT pack.
- Never ship mock adapters that fake success when the external binary is
  absent.
- Never pass unsanitized user input to shell strings; use argument arrays.

## Related Standards

- [Harnessing Convention](../../conventions/harnessing.md)
- [Code Mode Convention](../../conventions/code-mode.md)
- [THIRD_PARTY_NOTICES](../../THIRD_PARTY_NOTICES.md)
