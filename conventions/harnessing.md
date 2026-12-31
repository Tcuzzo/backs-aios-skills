# Harnessing Convention

**License:** MIT  
**Status:** Public Portable Standard (`backs-aios` v0.10.0)  
**Schema:** [skill-frontmatter.schema.json](../schemas/skill-frontmatter.schema.json)

## Purpose

Ground every coding-agent session deterministically before mutations while
keeping the human operator fully in control. A small model inside a strong,
predictable harness beats an ungrounded large model running loose.

## Core Contract

1. **Boot before edit.** The agent's first action reads the declared boot
   directory or manifest file. Pin foundation files by SHA-256 so drift is
   detected immediately instead of silently altering behavior.
2. **Role-based, model-agnostic dispatch.** Skills and playbooks name
   capability roles (`plan`, `builder`, `worker`, `grader`, `routing_decision`),
   never vendor or versioned model identifiers. The active runtime resolves
   roles to configured endpoints.
3. **Author-disjoint grading (`builder != grader`).** The execution context that
   authors a change must never certify its own pass verdict. Independent review
   runs in a fresh session with the author's reasoning removed and exact frozen
   artifacts supplied.
4. **Workspace isolation.** Source-of-truth checkouts and serving/deploy trees
   remain read-only. Edits, builds, tests, and scratch files live in isolated
   worktrees or sandbox directories outside source and deploy roots.
5. **No operator lockout.** Harness hooks supply context and check integrity;
   they carry an explicit kill/off switch and never block, restrict, or quiz
   the human principal on routine actions.
6. **Status honesty.** Work stays `STILL-BUILDING` until landed, blind-graded,
   and verified on the real target surface. Passing a unit test or mock probe
   alone is never reported as `PROVEN`.

## Skill Metadata Alignment

Skills conforming to this convention declare:

```yaml
license: MIT
effort: free
convention_refs:
  - harnessing
```

Optional runtime-specific bindings (local boot modules, pinned manifests, test
runners, and credential references) belong in an adjacent private pack outside
MIT scope — never inside public skill prose.

## Related Conventions

- [Pre/Post Hooking Convention](pre-post-hooking.md)
- [Code Mode Convention](code-mode.md)
- [CodeMod Convention](codemod.md)
- [NOTICE](../NOTICE.md) and [THIRD_PARTY_NOTICES](../THIRD_PARTY_NOTICES.md)
