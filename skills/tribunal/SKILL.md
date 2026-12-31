---
name: tribunal
description: Use when convening an author-blind, capability-resolved tribunal on a change and looping on every blocking finding until all jurors pass.
license: MIT
---

# Tribunal Command

Load and execute the complete [blind-tribunal skill](../blind-tribunal/SKILL.md)
on the current diff or the user's supplied scope, using the
[grading-verification play](../../plays/grading-verification.md) as the delivery bar. In
a copied portable install, load
`~/.local/share/backs-aios/current/skills/blind-tribunal/SKILL.md` and
`~/.local/share/backs-aios/current/plays/grading-verification.md` instead. Preserve
author redaction, non-author independence, and the repair/reconvene loop.

Order, every round:

1. Run [sniper-testing](../sniper-testing/SKILL.md) on the touched files and keep its output.
2. Run the [clean-code-gauntlet](../clean-code-gauntlet/SKILL.md) on the same scope and keep its CRAP table and mutation report. The gauntlet does not judge; the tribunal does.
3. Build the author-redacted envelope: whole current files, the red commit, and that evidence.
4. Seat eight fresh, blind subagents, one attribute card each (see the [blind-tribunal skill](../blind-tribunal/SKILL.md)): defect, proportion, operator_consequence, reversibility, state_continuity, resource_economy, boundary_condition, telemetry.
5. All eight PASS with resolvable evidence, or it does not land. No resolvable evidence is VOID, never PASS. Every finding becomes a new failing test; fix it and re-convene all eight.

Independence is a fresh, author-disjoint session. Model family never matters and is never required.
