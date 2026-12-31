# CodeMod Convention

**License:** MIT  
**Status:** Public Portable Standard (`backs-aios` v0.10.0)  
**Schema:** [codemod-spec.schema.json](../schemas/codemod-spec.schema.json)

## Purpose

Route multi-file mechanical edits and static invariant sweeps through
compiler-accurate AST engines rather than LLM line-by-line rewrites. AST
transforms preserve comments, formatting, and syntax validity at a fraction of
token cost.

## Core Contract

1. **Threshold trigger.** Any mechanical rename, import move, prop migration,
   or invariant sweep touching `4+` files uses AST CodeMod before manual
   rewriting.
2. **Scope-aware AST engines.** Use concrete syntax tree preservation for
   Python (`libcst`) and compiler AST APIs for JavaScript/TypeScript
   (`typescript_compiler`). String replace is forbidden where syntax scope
   matters.
3. **Four-step workflow.**
   - `engines`: Confirm required AST parser engine availability.
   - `preview`: Emit unified diffs and estimated token savings with zero disk
     writes.
   - `fixture`: Verify positive and negative fixtures against the planned
     transform or rule pack.
   - `apply`: Write atomically inside an isolated sandbox only after preview
     and fixture checks pass.
4. **Refuse unsafe targets.** Refuse `apply` operations targeting protected
   guard paths, symlinks escaping the sandbox root, read-only source roots, or
   live deploy trees.
5. **Declarative YAML rule packs.** Express recurring static invariants as
   versioned YAML rules paired with positive and negative test fixtures run in
   CI.

## Related Conventions

- [Harnessing Convention](harnessing.md)
- [Pre/Post Hooking Convention](pre-post-hooking.md)
- [Code Mode Convention](code-mode.md)
