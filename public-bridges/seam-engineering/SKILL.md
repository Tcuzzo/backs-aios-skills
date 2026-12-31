---
name: seam-engineering
description: "Use when repairing a bug or closing out an audit or bug hunt. Fixes the flaw class once at its shared primitive, sweeps every sibling, lands a guard that catches the next instance, and closes every surfaced finding with no silent deferrals."
license: MIT
effort: free
convention_refs:
  - harnessing
  - codemod
tags:
  - seam
  - class-fix
  - whole-seam-closure
  - structural-guard
  - repair
---

# Seam Engineering

**Effort:** free — pure repair discipline: one class fix at the shared
primitive instead of N point patches.

A seam is closed correctly and completely, or it is not closed. Quick point
patches leave sibling bugs behind to resurface later.

## When to Run

- A reported bug, failing test, or audit finding list needs durable closure.
- You feel tempted to patch one caller instead of fixing the shared primitive.

## Steps

1. **Root cause with evidence.** Reproduce the failure with a real command,
   trace, or failing test pointing directly at the faulty seam.
2. **Name the flaw class.** State the family of defect in one clear sentence
   and locate where siblings could repeat it.
3. **Fix vertically at the shared primitive.** Repair the root contract once
   rather than stacking compensating patches across callers.
4. **Sweep siblings horizontally.** Check every caller, adapter, and sibling
   file using AST search or CodeMod rule sweeps when `4+` files are involved.
5. **Land a structural guard.** Add a deterministic test or rule pack that fails
   loud if the same flaw class returns.
6. **Close every surfaced finding.** Resolve every finding in scope or record
   an evidence-backed refutation — no silent deferrals.

## Hard Rules

- Never flip a valid test to bless defective behavior.
- Never silently defer surfaced findings to future notes while calling the seam
  closed.
- Never introduce a new crash or partial-state leak inside error handling or
  rollback logic.
- Never skip the structural guard after fixing a repeatable defect class.

## Related Standards

- [Harnessing Convention](../../conventions/harnessing.md)
- [CodeMod Convention](../../conventions/codemod.md)
