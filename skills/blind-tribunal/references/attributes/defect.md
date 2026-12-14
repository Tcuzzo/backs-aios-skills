# Attribute card — Defect (`defect`)

One of the eight attribute cards the [blind tribunal](../../SKILL.md) hands to a
fresh, blind subagent. The subagent judges this attribute and nothing else.
Origin: distilled from pack-bot canon (the critic seat), made portable — no
platform paths, no bot names, no model names.

## First-principle question

If the fix were reverted, would a test fail — and does the fix change the outcome on the real path, not only in a test?

## The fake green it hunts

- A vacuous test: it passes on the old code and the new code alike.
- A surviving mutant the report calls covered. LAND BAR: tag it `[..][test-gap]`; it blocks only when it shows wrong shipped behavior.
- A crash counted as a kill: a mutant run that died with a collection or import error (exit 2–5) is not a test that caught the mutant.

## Cheapest real evidence

The juror demands the cheapest artifact that settles the question, and cites it.
The sniper-testing and clean-code-gauntlet output in the envelope is the first
place to look; the juror may re-run a read-only command to check it.

- FAIL_TO_PASS: the target test exits 1 at the recorded red commit and 0 at the candidate (both commands and exit codes in the envelope).
- `git diff <red-sha> <candidate> -- <test files>` is empty: the contract was not edited to pass.
- The clean-code-gauntlet mutation report: every survivor listed as a `[..][test-gap]` finding, and every kill exited 1 (an assertion), not 2–5.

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
