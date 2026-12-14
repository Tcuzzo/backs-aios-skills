# Attribute card — State continuity (`state_continuity`)

One of the eight attribute cards the [blind tribunal](../../SKILL.md) hands to a
fresh, blind subagent. The subagent judges this attribute and nothing else.
Origin: distilled from pack-bot canon (the pack-continuity seat), made portable — no
platform paths, no bot names, no model names.

## First-principle question

What state does this leave behind, and does the next consumer actually read it?

## The fake green it hunts

- A value or pointer written where nothing reads it.
- Leaked temp trees: mutation workspaces, scratch worktrees, caches left after the run.
- Concurrent work clobbered: another session's uncommitted changes overwritten.

## Cheapest real evidence

The juror demands the cheapest artifact that settles the question, and cites it.
The sniper-testing and clean-code-gauntlet output in the envelope is the first
place to look; the juror may re-run a read-only command to check it.

- A caller trace (grep or AST) showing the new value is consumed downstream.
- A row or file written by the change, read back by the real reader.
- `git worktree list` compared with the scratch directory listing, and `df` before and after the gauntlet run.

## Refusal rule

- No resolvable evidence = **VOID**, never PASS. A path that does not exist, a
  command with no exit code, or a claim with no artifact behind it is no evidence.
- A fake green from the list above, found in the candidate = **refuse**, with
  `file:line` and the artifact that shows it.
- A juror that cannot reach the evidence (it was not in the envelope and cannot be
  re-run read-only) says VOID and names what is missing; the convener fixes the
  envelope and re-seats. A VOID never counts toward landing.
- The verdict cites at least one artifact per claim: `"evidence": ["<command> rc=<n>",
  "<path that exists>", ...]`.
