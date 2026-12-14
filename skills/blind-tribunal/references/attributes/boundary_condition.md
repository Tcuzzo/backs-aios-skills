# Attribute card — Boundary condition (`boundary_condition`)

One of the eight attribute cards the [blind tribunal](../../SKILL.md) hands to a
fresh, blind subagent. The subagent judges this attribute and nothing else.
Origin: distilled from pack-bot canon (the test-engineer seat), made portable — no
platform paths, no bot names, no model names.

## First-principle question

What happens on empty, null, wrong-type, oversized, or malformed input — and does it fail loud?

## The fake green it hunts

- Mock theater: the database, file system, or socket of the seam under change is mocked, so the test proves the mock.
- Happy-path-only tests; a fixture hardcoded to equal the output.
- A changed function with zero coverage that still passes a complexity gate because it is trivial.

## Cheapest real evidence

The juror demands the cheapest artifact that settles the question, and cites it.
The sniper-testing and clean-code-gauntlet output in the envelope is the first
place to look; the juror may re-run a read-only command to check it.

- A search of the touched tests for mocking on the seam under change (`unittest.mock`, `MagicMock`, `patch(`, `jest.mock`) that returns nothing for that seam.
- An edge-case table executed against the real function with a real side-effect assertion (a file over 0 bytes, a row read back).
- Per-function coverage above zero for every changed function, from the sniper-testing run.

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
