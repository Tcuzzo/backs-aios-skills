---
name: punchir-auto-flop
description: "Deterministic prose-to-IR compaction workflow that archives raw Markdown immutably, writes a co-located PUNCHCARD metadata file, enforces >= 95% exact fidelity, and exposes bounded slice reads."
license: MIT
effort: free
convention_refs:
  - harnessing
  - code-mode
tags:
  - punchir
  - compaction
  - archive
  - slice
  - tokens
---

# PunchIR Auto-Flop Compactor

**Effort:** free — zero-LLM-cost deterministic compaction with immutable
archival and bounded line-slice retrieval.

Replace repeated loading of long Markdown specs and guides with compact YAML
mirrors plus a co-located `PUNCHCARD.yaml` lock file. Keep raw prose archived
on disk so agents pull only the exact section they need when ambiguity appears.

## When to Run

- Long reference documents or skill guides repeatedly consume prompt budget.
- You want verifiable SHA-256-locked summaries with instant fallback to the
  original source text.

## Steps

1. **Protect verbatim law files.** Authority, constitution, and manifest files
   use lossless line-pointer cards (`lossy: false`, fidelity `1.0`). Never
   lossy-compress them.
2. **Build section pointers.** Map each Markdown heading slug to its exact
   1-indexed start and end line numbers.
3. **Compile compact YAML IR.** Extract headings, relative paths, CLI flags,
   code symbols, and prohibition clauses into a deterministic YAML index.
4. **Enforce fail-closed fidelity.** Require exact rational `>= 95.0%` anchor
   coverage and polarity preservation. If a document fails the gate or cannot
   shrink, fall back honestly to the full verbatim source rather than shipping a
   lossy summary.
5. **Archive immutably.** Store the raw source bytes keyed by SHA-256 prefix
   inside the private archive directory (never delete raw prose).
6. **Slice on demand.** When an agent hits ambiguity, read only the requested
   section slug with a bounded line limit (for example, `max_lines=60`).

## Hard Rules

- Never delete archived raw source prose.
- Never claim `blind_verified: true` for deterministic auto-compaction.
- Never lossy-compress pinned law or authority documents.
- Never accept rounded percentages below exact `95/100`.

## Related Standards

- [Harnessing Convention](../../conventions/harnessing.md)
- [Code Mode Convention](../../conventions/code-mode.md)
