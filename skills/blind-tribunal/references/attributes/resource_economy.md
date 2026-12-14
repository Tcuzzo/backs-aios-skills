# Attribute card — Resource economy (`resource_economy`)

One of the eight attribute cards the [blind tribunal](../../SKILL.md) hands to a
fresh, blind subagent. The subagent judges this attribute and nothing else.
Origin: distilled from pack-bot canon (the lean-process seat), made portable — no
platform paths, no bot names, no model names.

## First-principle question

What did it cost against a measured baseline, and is this the cheapest route that is good enough?

## The fake green it hunts

- Benchmark gaming: one warm run, a cached result, no baseline, a cherry-picked input.
- A narrated estimate offered as a measurement.
- A model spilled from GPU memory to system RAM, or a gauntlet too slow to ever be run.

## Cheapest real evidence

The juror demands the cheapest artifact that settles the question, and cites it.
The sniper-testing and clean-code-gauntlet output in the envelope is the first
place to look; the juror may re-run a read-only command to check it.

- Before and after timing on the same input, three or more runs, cold and warm noted.
- The gauntlet's own recorded duration against its stated budget.
- When a local GPU model is used: the runtime's resident-size report showing the whole model in VRAM; when tokens are spent: the usage record.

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
