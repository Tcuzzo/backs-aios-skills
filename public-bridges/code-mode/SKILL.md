---
name: code-mode
description: "Read-execute discipline replacing verbose prose dumps with typed sandboxed calls, exact local token-budget packing, stat-keyed caching, spec-file indirection, and symbolic credential references."
license: MIT
effort: free
convention_refs:
  - code-mode
  - harnessing
tags:
  - code-mode
  - tokens
  - sandbox
  - caching
  - schemas
---

# Code Mode — Typed Read-Execute Discipline

**Effort:** free — deterministic local code handles counting, filtering,
indexing, and schema checks so model tokens stay focused on judgment.

## When to Run

- An agent would otherwise paste large files, repetitive tool transcripts, or
  unbounded JSON into context.
- Repeated parses of large static YAML or JSON configs slow down orchestration.
- Oversized task specs risk OS command-line `ARG_MAX` limits.

## Steps

1. **Validate the envelope.** Confirm inputs and outputs match
   [codemode-call.schema.json](../../schemas/codemode-call.schema.json) with
   explicit `call_id`, `operation`, `max_tokens`, `ok`, and `error`.
2. **Count and pack deterministically.** Measure blocks with a local tokenizer
   (or byte-based estimator) and use binary search to pack the highest-ranked
   blocks inside `max_tokens`.
3. **Cache by stat or digest.** Key parsed config indexes by
   `(mtime_ns, size)` or content SHA-256 rather than reparsing unchanged files.
4. **Use `spec_file` indirection.** Pass large specifications via files in
   isolated scratch storage rather than long shell arguments.
5. **Reference secrets symbolically.** Pass `credential_ref` names only; let
   the runtime vault resolve values internally without printing secrets.
6. **Return compact summaries.** Emit concise structured findings plus an
   artifact pointer for bounded follow-up slice reads.

## Hard Rules

- Never print raw secrets, tokens, or private endpoints in call envelopes or
  stdout logs.
- Never run unguarded arbitrary code with ambient credentials or unbounded
  timeouts.
- Never exceed `max_tokens` by appending unmeasured trailing prose.

## Related Standards

- [Code Mode Convention](../../conventions/code-mode.md)
- [Harnessing Convention](../../conventions/harnessing.md)
