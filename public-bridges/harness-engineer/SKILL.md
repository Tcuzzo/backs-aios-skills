---
name: harness-engineer
description: "Design, audit, and right-size role-based agent harnesses so cheap worker lanes handle bounded parallel work while high-capability roles focus on planning, architecture, and independent grading."
license: MIT
effort: light
convention_refs:
  - harnessing
  - pre-post-hooking
tags:
  - harness
  - delegation
  - roles
  - cost-efficiency
  - audit
---

# Harness Engineer — Role-Based Harness Design and Audit

**Effort:** light — audits existing harness pairs, routing roles, and cost
ratios before spinning up expensive parallel runs.

## When to Run

- Expensive planning models are doing repetitive mechanical edits that bounded
  worker harnesses can execute.
- Parallel sub-agent harnesses are missing, drifted, or misrouted to heavy
  reasoning lanes.
- Hook behavior differs inconsistently across coding hosts.

## Steps

1. **Inventory active harnesses.** Map each task role (`plan`, `builder`,
   `worker`, `grader`, `routing_decision`) to its prompt contract, tools,
   timeouts, and verification gates.
2. **Enforce role-only definitions.** Remove hardcoded vendor or versioned
   model identifiers from skills and playbooks. Bind models solely in runtime
   configuration.
3. **Pair primary and worker harnesses.** Give heavy planning or review
   harnesses lightweight, bounded worker counterparts with tight tool lists and
   explicit stop conditions.
4. **Unify lifecycle hooks.** Align `SessionStart`, `UserPromptSubmit`,
   `PreToolUse`, `PostToolUse`, and `Stop` behavior through one canonical
   resolver following
   [Pre/Post Hooking Convention](../../conventions/pre-post-hooking.md).
5. **Measure quality per dollar.** Compare bounded task pass rates, retry
   counts, and wall-clock latency before and after tuning. Keep only proven
   simplifications.

## Hard Rules

- Never hardcode vendor model IDs inside portable skill files.
- Never allow a builder harness to certify its own grading verdict.
- Never add human-facing approval friction when fixing agent-side drift.
- Never hide broken hooks behind silent fallback paths.

## Related Standards

- [Harnessing Convention](../../conventions/harnessing.md)
- [Pre/Post Hooking Convention](../../conventions/pre-post-hooking.md)
