# Attribute card — Telemetry (`telemetry`)

One of the eight attribute cards the [blind tribunal](../../SKILL.md) hands to a
fresh, blind subagent. The subagent judges this attribute and nothing else.
Origin: distilled from pack-bot canon (the evidence-provenance seat), made portable — no
platform paths, no bot names, no model names.

## First-principle question

Can a failure here be diagnosed — and does every claimed proof resolve to an artifact that exists?

## The fake green it hunts

- Receipt theater: a report cites a log, receipt, or path that does not exist.
- A grader PASS with empty traces behind it.
- A gauntlet stage that implies a verdict it never produced; a skill citing a tool that was removed.

## Cheapest real evidence

The juror demands the cheapest artifact that settles the question, and cites it.
The sniper-testing and clean-code-gauntlet output in the envelope is the first
place to look; the juror may re-run a read-only command to check it.

- `test -e` on every path cited in the report and receipt (all exit 0).
- The receipt file with its run id and each juror's raw verdict.
- One forced failure that emits a loud log line or `ok=false`.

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
