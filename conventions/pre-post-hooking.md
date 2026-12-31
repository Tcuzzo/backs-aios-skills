# Pre/Post Hooking Convention

**License:** MIT  
**Status:** Public Portable Standard (`backs-aios` v0.10.0)  
**Schema:** [hook-event.schema.json](../schemas/hook-event.schema.json)

## Purpose

Define one portable lifecycle hook contract across IDE and CLI coding hosts
(Claude Code, Codex CLI, Cursor, OpenCode, and compatible Agent Skills
runtimes). Hosts map native event names onto five canonical events without
splitting policy logic across host-specific scripts.

## Canonical Events

| Event | When It Fires | Primary Responsibility |
| --- | --- | --- |
| `SessionStart` | New session or context reset | Deliver pinned grounding context within budget. |
| `UserPromptSubmit` | Operator sends a prompt | Refresh minimal routing/context cues without hiding input. |
| `PreToolUse` | Before a tool call executes | Validate scope, protected paths, and safe workspace bounds. |
| `PostToolUse` | After a tool call finishes | Verify real file, AST, lint, or test side effects. |
| `Stop` | Agent attempts to end its turn | Check incomplete obligations within bounded time limits. |

## Core Contract

1. **Single gate authority (no silent stand-down).** When multiple hook scopes
   are loaded (user, project, plugin), every scope dispatches to one canonical
   gate resolver. A hook never skips assuming another scope already ran.
2. **Fail-loud policy gates vs. non-destructive context delivery.** Missing or
   corrupt policy evaluators emit an explicit diagnostic on stderr and exit
   non-zero (`exit 2` for hard policy blocks). Optional context delivery warns
   clearly and honors the explicit `AIOS_GATE=off` kill-switch.
3. **Import-path hygiene.** Python hook launchers strip their own script
   directory from `sys.path` before importing stdlib modules so stray local
   files cannot shadow standard libraries.
4. **Bounded timeouts and strict output validation.** Subprocess hook adapters
   (especially `Stop` continuations) enforce hard wall-clock timeouts and
   validate JSON output shape before emitting responses to the host.
5. **Context budget caps.** `SessionStart` and `UserPromptSubmit` payloads
   honor explicit `additionalContextLimit` caps (for example, `32768` chars) so
   grounding never crowds out operator prompts or task context.
6. **Post-tool verification.** `PostToolUse` inspects actual side effects on
   disk, AST integrity, or command output rather than trusting exit code `0`
   alone.

## Security & Portability Rules

- Hook configs use portable placeholders or plugin-root variables, never
  hardcoded host usernames, private IPs, or local drive letters.
- Hook logs redact tokens, credentials, and disallowed email addresses before
  printing diagnostics.

## Related Conventions

- [Harnessing Convention](harnessing.md)
- [Code Mode Convention](code-mode.md)
- [CodeMod Convention](codemod.md)
