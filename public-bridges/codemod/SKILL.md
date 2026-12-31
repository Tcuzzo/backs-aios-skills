---
name: codemod
description: "Compiler-accurate AST refactoring workflow (LibCST for Python, TypeScript Compiler API for JS/TS) using engines, preview, fixture verification, and sandboxed atomic apply."
license: MIT
effort: light
convention_refs:
  - codemod
  - harnessing
tags:
  - codemod
  - ast
  - libcst
  - typescript
  - refactor
---

# CodeMod — Deterministic AST Code Transformations

**Effort:** light — AST transforms execute in milliseconds and avoid burning
model tokens on mechanical multi-file edits.

Use scope-aware AST engines instead of hand-editing or regex-replacing across
many files. Comments, formatting, and string literals stay intact.

## When to Run

- Any mechanical rename, import move, keyword migration, or prop update
  touching `4+` files.
- Recurring static invariants that belong in versioned YAML rule packs with
  positive and negative fixtures.

## Steps

1. **Check engines.** Verify parser availability (`libcst` for Python,
   `typescript_compiler` for JavaScript and TypeScript) before planning edits.
2. **Preview first.** Generate unified diffs and estimated token savings with
   zero writes to disk. Review edge cases and untouched string literals.
3. **Verify fixtures.** Run positive and negative fixture cases against the
   planned transform or declarative YAML rule pack.
4. **Apply atomically in an isolated sandbox.** Write changes only inside a
   dedicated worktree or sandbox directory using temp-file plus atomic replace.
5. **Run sniper checks.** Execute lint, type checks, and only the test files
   covering modified modules.

## Hard Rules

- Never use naive string replace when syntax scope matters.
- Never apply transforms directly to read-only source roots, live deploy
  trees, protected guard paths, or symlinks escaping the sandbox root.
- Never embed raw credentials, tokens, or real host topology in rule packs or
  fixtures.
- Always conform to the portable transform contract in
  [codemod-spec.schema.json](../../schemas/codemod-spec.schema.json).

## Related Standards

- [CodeMod Convention](../../conventions/codemod.md)
- [Harnessing Convention](../../conventions/harnessing.md)
