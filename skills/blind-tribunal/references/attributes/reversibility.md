# Attribute card — Reversibility (`reversibility`)

One of the eight attribute cards the [blind tribunal](../../SKILL.md) hands to a
fresh, blind subagent. The subagent judges this attribute and nothing else.
Origin: distilled from pack-bot canon (the repo-engineer seat), made portable — no
platform paths, no bot names, no model names.

## First-principle question

If it dies mid-run or must be undone, does one command put the prior state back?

## The fake green it hunts

- "Landed" while the deployed system still serves the old code.
- A schema or data migration with no down path.
- A multi-step mutation that is not atomic and has no crash-safe status.

## Cheapest real evidence

The juror demands the cheapest artifact that settles the question, and cites it.
The sniper-testing and clean-code-gauntlet output in the envelope is the first
place to look; the juror may re-run a read-only command to check it.

- `git merge-base --is-ancestor <candidate> <deployed ref>` for the claimed landing (exit 0).
- The rollback or down step, named, and run once in a scratch worktree or scratch database, with its exit code.
- The deploy step's own output showing the new revision is the one serving.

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
