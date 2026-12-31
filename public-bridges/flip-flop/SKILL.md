---
name: flip-flop
description: "Bidirectional intent-to-contract translation protocol separating raw human prose (File 1) from compact machine contracts (File 2) with exact rational >= 95% reconstruction fidelity checks."
license: MIT
effort: free
convention_refs:
  - harnessing
  - code-mode
tags:
  - flip-flop
  - contract
  - fidelity
  - compression
  - verification
---

# Flip-Flop — Bidirectional Intent and Contract Translator

**Effort:** free — deterministic two-file contract protocol with exact rational
fidelity scoring.

Separate raw human prose from compact machine contracts so neither drifts from
the other. File 1 carries full human context; File 2 carries only the structured
contract with zero raw File 1 prose leakage.

## When to Run

- A complex prose brief or spec must become a tight YAML or JSON contract.
- A downstream agent needs to reconstruct human intent from a compact card
  without reading pages of raw conversation.
- A polarity, modal, numeric, or conditional constraint cannot be silently
  dropped during summarization.

## Steps

1. **Separate File 1 and File 2.** Keep original prose untouched in File 1.
   Emit the structured contract in File 2 without pasting raw prose paragraphs.
2. **Extract thematic anchors.** Break File 1 headings and key rules into
   deterministic anchor keyword sets (obligations, prohibitions, conditionals,
   numbers, comparators).
3. **Run an independent reconstruction check.** Give File 2 alone to a fresh
   review context (builder != grader) and ask it to reconstruct the original
   intent without seeing File 1.
4. **Enforce exact rational fidelity.** Compare coverage using exact rational
   arithmetic (`matched * 100 / total >= 95 / 100`). Do not round `94.99%` up
   to pass.
5. **Preserve polarity and numbers.** Reject any contract that flips a
   prohibition, drops a conditional (`unless`, `only if`, `except`), or alters
   a numeric comparator.
6. **Seal with SHA-256.** Record `file1_sha256`, `file2_sha256`, token
   estimates, and measured coverage on the card so stale contracts fail loud.

## Hard Rules

- Never leak File 1 raw prose paragraphs into File 2.
- Never pass a contract below exact rational `95.0%` anchor fidelity.
- Never drop or invert `must not`, `never`, `unless`, or numeric bounds.
- Never let the authoring session certify its own blind reconstruction pass.

## Related Standards

- [Harnessing Convention](../../conventions/harnessing.md)
- [Code Mode Convention](../../conventions/code-mode.md)
