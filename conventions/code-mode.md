# Code Mode Convention

**License:** MIT  
**Status:** Public Portable Standard (`backs-aios` v0.10.0)  
**Schema:** [codemode-call.schema.json](../schemas/codemode-call.schema.json)

## Purpose

Replace token-heavy prose dumps and repeated tool chatter with deterministic,
sandboxed read-execute calls. Models reason only where judgment is required;
deterministic code handles counting, slicing, indexing, filtering, and schema
enforcement.

## Core Contract

1. **Typed envelope IO.** Every read-execute invocation passes validated JSON
   matching a declared schema (for example, JSON Schema or grammar constraints)
   and returns a compact envelope with explicit `ok`, `error`, token metrics,
   and artifact pointers.
2. **Exact local token budgeting.** Measure candidate text with a local
   tokenizer (such as `tiktoken` or a deterministic byte-length estimator) and
   pack ranked blocks via binary search so output never exceeds `max_tokens`.
3. **Stat-keyed caching.** Cache parsed large YAML/JSON indexes by
   `(mtime_ns, size)` or content SHA-256 instead of re-parsing static specs on
   every turn.
4. **Large-spec file indirection.** Pass oversized payloads through a
   `spec_file` path inside isolated scratch storage instead of command-line
   arguments that risk OS `ARG_MAX` failures.
5. **Zero ambient authority.** Read-execute probes run inside constrained
   sandboxes with explicit allowlists and bounded timeouts. Secrets never print
   to stdout or prompts; callers pass symbolic `credential_ref` identifiers
   resolved by the runtime vault.

## Read-Execute Pattern

1. Probe or index data locally inside the sandbox (`read`).
2. Filter, aggregate, or transform deterministically in code (`execute`).
3. Return only the compact structured result plus an artifact pointer for
   bounded follow-up slicing (`slice`).

## Related Conventions

- [Harnessing Convention](harnessing.md)
- [Pre/Post Hooking Convention](pre-post-hooking.md)
- [CodeMod Convention](codemod.md)
