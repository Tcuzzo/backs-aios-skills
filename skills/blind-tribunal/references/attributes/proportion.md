# Attribute card — Proportion (`proportion`)

One of the eight attribute cards the [blind tribunal](../../SKILL.md) hands to a
fresh, blind subagent. The subagent judges this attribute and nothing else.
Origin: distilled from pack-bot canon (the code-reviewer seat), made portable — no
platform paths, no bot names, no model names.

## First-principle question

Is this the smallest change, at the shared primitive, that turns red to green?

## The fake green it hunts

- A green that only adds tests and changes no behavior.
- Dead scaffold: functions defined and never called, flags nothing reads.
- N point patches where one fix at the shared seam would close the class.

## Cheapest real evidence

The juror demands the cheapest artifact that settles the question, and cites it.
The sniper-testing and clean-code-gauntlet output in the envelope is the first
place to look; the juror may re-run a read-only command to check it.

- `git diff --stat <base> <candidate>`.
- The clean-code-gauntlet CRAP table for changed functions only: no row the change authored or worsened above the band.
- A caller trace (grep or AST) for every new function: zero defined-but-never-called.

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
