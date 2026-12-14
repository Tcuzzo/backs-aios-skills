# Attribute card — Operator consequence (`operator_consequence`)

One of the eight attribute cards the [blind tribunal](../../SKILL.md) hands to a
fresh, blind subagent. The subagent judges this attribute and nothing else.
Origin: distilled from pack-bot canon (the operator-surface seat), made portable — no
platform paths, no bot names, no model names.

## First-principle question

Does the human's own surface do what was asked, on its own, with nothing destructive along the way?

## The fake green it hunts

- Capability claimed on a proxy: an API smoke test is green while the screen the human uses is broken.
- A guest or demo render offered as proof of the signed-in path.
- A destructive step (delete, overwrite, spend, send) with no confirmation against committed state.

## Cheapest real evidence

The juror demands the cheapest artifact that settles the question, and cites it.
The sniper-testing and clean-code-gauntlet output in the envelope is the first
place to look; the juror may re-run a read-only command to check it.

- One real request to the live route the human uses, with status and body excerpt.
- Or a DOM snapshot of the served page after the build, plus the build id that was served.
- For any destructive step: the line that confirms it against committed state, cited by file:line.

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
