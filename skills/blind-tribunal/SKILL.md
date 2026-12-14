---
name: "blind-tribunal"
description: "Use when an autonomous change needs an independent grade before landing and no human is in the loop. Convenes eight blind, capability-resolved jurors (one lens each — defect, proportion, operator consequence, reversibility. Trigger words: blind tribunal, grill tribunal, tribunal, jurors, eight lenses, independent grade, convene, blind grade, independent grade, grade before landing, eight attributes,. eight attributes, attribute cards"
license: "MIT"
---

# Blind Tribunal
**Effort:** heavy — eight juror seats, one lens each, routed by tier to the cheapest sufficient rung and re-convened on fresh envelopes every round until unanimous; spend it on autonomous changes that land with no human review. Removes: rogue landings gated by nothing but the builder's own word.

The grading loop that lets the human walk away without the agent going rogue.
A panel of jurors reviews the change blind, with authorship stripped. Every
finding becomes a new failing test. The loop repeats until every juror passes.
Nothing lands on the builder's word alone.

## When to run it

- Before landing any autonomous change no human will review.
- Any high-blast-radius change: security-shaped, data-touching, authority-adjacent.
- When one grader is not enough and you want independent lenses on the same artifact.

## Evidence first

Run the evidence before any juror sits.

1. **Sniper tests first.** Run [sniper-testing](../sniper-testing/SKILL.md) on the
   files the change touched. Keep its real output: each command, its exit code,
   per-function coverage for every changed function, and the mock search on the
   seam under change.
2. **Then the gauntlet.** Run the [clean-code-gauntlet](../clean-code-gauntlet/SKILL.md)
   on the same scope. Keep its CRAP table for changed functions and its mutation
   report (every kill with its exit code). The gauntlet does not judge; the
   tribunal does. Its numbers are evidence the jurors cite.

## The seats

Eight jurors, one lens each. Each is picked live from a rung that carries the
lens's required capability, with the authoring execution that built recorded as
provenance on the run record (`--builder`, `builder_family`, where the runner
the operator actually uses carries them) so the resolver — where one exists —
can refuse that exact authoring execution out loud before any dispatch. The
authoring execution and any session that inherited the builder's conversation
or context are disqualified by recorded evidence, not by a model or family
label; a fresh, author-disjoint session that carries none of that conversation
may always use the same model, rung, or family.
A juror asked to check everything checks nothing well.

| Juror | Lens id | Tier | The question it asks |
| --- | --- | --- | --- |
| Defect | `defect` | generalist | What actually breaks? Logic flaws, syntax errors, new defects. |
| Proportion | `proportion` | generalist | Is this the right size? Over-engineered, or scaled to the intent? |
| Consequence | `operator_consequence` | operator safety | If a human operator runs this, what is destructive, unsafe, or harmful? |
| Reversibility | `reversibility` | deep state | Irreversible side effects? If it dies mid-run, can the system roll back cleanly? |
| Continuity | `state_continuity` | deep state | Orphaned variables, clobbered global state, dropped context downstream nodes need? |
| Economy | `resource_economy` | fast structural | Unoptimized loops, redundant network/API calls, memory bloat? |
| Boundary | `boundary_condition` | fast structural | Null, empty, wrong-typed, or malformed inputs — does it fail gracefully? |
| Telemetry | `telemetry` | operator safety | Can a failure here be diagnosed from the logs and error handling? |

Each lens has one attribute card in `references/attributes/<lens id>.md`. A card
carries four parts: the first-principle question, the fake green the lens hunts,
the cheapest real evidence it demands, and the refusal rule. A juror gets its own
card and no other.

## The routing tiers (cheapest sufficient route first)

Route each tier to what the lens needs, not to the biggest model you own:

- **deep state** (reversibility, state_continuity): your largest context + deepest
  reasoning, ideally through an agentic harness that can READ the repository (never
  write) so the juror can trace a state change from producer to consumer and run the
  named tests. Run harness jurors read-only (`codex exec --sandbox read-only`; a
  read-only tool catalog on a claude harness) and void any verdict whose dispatch
  changed repository bytes, naming the paths. Header: *trace every state change across the whole workflow before you judge.*
- **fast structural** (boundary_condition, resource_economy): the cheapest measured
  sufficient configured route that meets the lens's needs. A local model must see the WHOLE artifact or it does
  not judge: size the request's context window to the prompt (`num_ctx` on Ollama — the
  server default is 4096 tokens and it truncates silently; measured 2026-09-04, a
  16B juror "passed" a 124 KB diff it never saw, citing a file that does not exist)
  and refuse, before sending, a prompt the rung cannot hold. When an optional verifier
  is fused with the primary it judges the same prompt and the local primary verdict
  stands on its own evidence when the verifier is unavailable (no cloud rung live),
  flagged **UNVERIFIED** in the review and the summary — never silently "verified".
  An independently sufficient local verdict is allowed to PASS without a cloud rung
  or a fused verifier when the task contract does not require one; only a verifier
  the task contract actually requires is HOLD when absent. Local judges obey the
  same evidence floor as cloud judges: no vendor-based guarantee, no mandatory cloud
  requirement when the local judge is independently sufficient. After every local
  call read the node's own numbers: cap the answer (`num_predict`), refuse an answer
  whose prompt filled the window (`prompt_eval_count` + answer budget ≥ `num_ctx`
  is a measured truncation), and check residency (`size_vram == size` on `/api/ps`) —
  a model spilled to system RAM is unloaded and its answer discarded. Header:
  *work fast and literal from the code in front of you.*
- **operator safety** (operator_consequence, telemetry): your strongest coder with
  safety grounding. Header: *think as the human who runs this on their own machine.*
- **generalist** (defect, proportion): a reliable large generalist. Header: *precise
  findings, no invented context.*

Every tier's ladder keeps enough eligible configured routes to carry the artifact, so
the tribunal still convenes when cloud is unavailable. Local and IDE-resident rungs
participate by configured eligibility — measured capacity, residency, and the
operator's live config decide availability; there is no fixed physical-location order.

**Solo rig.** When only one configured rung is available, independence still
comes from a fresh, author-disjoint context or session that never saw the
author's conversation. That session, with the author-redacted envelope and
frozen evidence bytes, IS the blind grader — the same capable model in a fresh
session is always allowed. The report records
the single-rung configuration as provenance, not as a weakened gate: the
separation is the session, not the model name.

## The builder is declared, and the exclusion is recorded session isolation

Builder exclusion used to be something jurors were asked to remember. In the
tribunal's own dogfood the operator-safety seat led with the very model that had built
the candidate, and nothing recorded or excluded it — the author graded its own work for
two rounds and every builder-is-not-grader claim on those rounds was unfounded. The
fix is to require RECORDED session-context evidence; family or model-label flags alone
cannot identify a session and the public pack ships none. What follows is therefore conditional on the runner the operator actually uses.

- **Convene with the builder named**, where the runner actually supports it
  (e.g. `--builder <identity>` where the runner knows such a flag; otherwise
  as a run-record field where the runner records it). The run record carries
  the authoring execution that built and `builder_family` for the resolver to
  read where the runner supplies it. The authoring execution and any session
  that inherited the builder's conversation or context are disqualified out
  loud, before any dispatch, on every ladder. A lens left with no rung HOLDS —
  it never falls back to the builder because the builder was the only seat
  left. The exclusion is the recorded authoring execution that built; it is
  recorded as provenance, not enforced as a blanket model, rung, family, or
  vendor gate. Family/provider flags are not session identity and do not by
  themselves exclude anyone.
- **Any capable model may sit in a fresh, author-disjoint session.** Model family
  is provenance only, never an admission rule. What is barred: a juror
  inheriting the builder's conversation or context.
- **Prove session isolation with recorded evidence, not a new model name:**
  after the first convene with the builder declared, the receipt must show the
  grader ran in a fresh, author-disjoint session that did not see the
  builder's conversation or inherit its context — and the envelope was
  author-redacted, frozen, and bound to the receipt before any juror was paid.
  The proof is the recorded session-context evidence, not a model or family
  label. `builder_family` (where the runner records it) is provenance, not a
  session identifier; any capable model may review in a fresh session.
- **Record the route as provenance:** the actual model, provider, transport, host,
  and fallback reason for each seat.
  The public pack ships no Fleet resolver; it does not enforce this exclusion
  for you.

## The footer names the lens, a rejected rung keeps its words, and the receipt is exact

Round 4 held two lenses with zero refusals, and every link was on the record. Three laws came out of it:

- **State the answer shape next to the answer.** The protocol footer carries the literal lens name (`"lens": "defect"`), never the `<your lens>` placeholder. A juror asked to recall the lens from 350 KB earlier, inside an artifact that names all eight lenses, answered the wrong lens three times in two rounds. Fill the placeholder at render time.
- **A rejected rung leaves its words on the record.** A wrong-lens answer or a voided verdict carries a bounded `raw_tail` on the rejected entry, so the next round reads the cause instead of inferring it.
- **Route depth is a measured capacity, not a magic floor.** Every tier should hold enough capability-sufficient rungs to absorb the expected failures; the configured ladder decides depth, not a universal "three cloud rungs" count. (`context_tokens` and `num_ctx` on Ollama; the 4096 default truncates silently.) One wrong lens plus one void must never hold a lens.
- **A structured verdict never shares its budget with thinking.** A reasoning model asked for a bare JSON verdict spent its whole 65536-token budget thinking about a 131k-token artifact and emitted nothing (`finish_reason=length`); the role's time ceiling then killed the next rung mid-walk. Reasoning channel and budget controls follow the route and the output shape — some clouds disable reasoning for JSON, others keep medium; recorded as a measured incident, not a universal rule. (`reasoning_effort: none` on clouds that let the channel be disabled; `finish_reason=length` on a structured verdict is a verdict rejection, not a slow pass.)
- **Nothing else writes into the tribunal's repo while it convenes.** A concurrent grader's status file inside the checkout changed bytes under a seat, and the organ voided that verdict honestly: it cannot attribute a change. Serialize writers, or convene on a separate worktree of the same commit.

## The envelope

Jurors never see the builder or the conversation. They see one envelope:

- **Whole current files** for every file the change touched, plus its test files.
  Never bare diff hunks — a hunk hides the surrounding contract and induces false findings.
- **The review contract**: the change's intent in one line, and the pass criteria.
- **The real evidence**: the red commit, the sniper-testing commands with exit codes
  and per-function coverage, and the clean-code-gauntlet CRAP table and mutation
  report. Jurors cite it; they never take the builder's summary of it.
- **One attribute card per juror.** Each juror gets its own card and no other.
- **Zero authorship.** No names, no model ids, no commit authors, no chat history.
  If identity leaks through, the envelope build fails loud — never grade un-blind.
- **No prose about the old behavior.** Describing what the code "used to do" plants
  phantom defects. The files speak for themselves.
- **Prior adjudications ride along.** A finding refuted with evidence in an earlier
  round is appended as `PRIOR_ADJUDICATIONS`; jurors judge it honestly. Never re-seat
  a juror to launder a refusal — fix the envelope or the code.

## Rendering the eight prompts (portable)

One prompt per lens: `<tier header>` + `<lens preamble>` + `<attribute card>` + `<envelope>` + `<output protocol>`.
Any runtime can do it with a dozen lines; the card files under `references/attributes/`
are the ONE place the attribute text lives. Each prompt goes to its own fresh subagent.

```python
lenses = {  # lens id -> (tier, preamble)
  "defect": ("generalist", "LENS: DEFECT. Blind juror. Check the code for logic flaws, syntax errors, and verify no new defects exist."),
  "proportion": ("generalist", "LENS: PROPORTION. Blind juror. Evaluate if this solution is over-engineered or appropriately scaled for the intent."),
  "operator_consequence": ("operator_safety", "LENS: OPERATOR CONSEQUENCE. Blind juror. Assess safety, destructive potential, and negative impacts if a human operator executes this code."),
  "reversibility": ("deep_state", "LENS: REVERSIBILITY. Blind juror. Evaluate if this execution leaves irreversible side effects. If it fails mid-execution, can the system cleanly rollback?"),
  "state_continuity": ("deep_state", "LENS: STATE CONTINUITY. Blind juror. Verify this slice does not orphan existing variables, clobber global state, or drop required context for downstream nodes."),
  "resource_economy": ("fast_structural", "LENS: RESOURCE ECONOMY. Blind juror. Check for unoptimized loops, redundant network/API calls, or unnecessary memory bloat."),
  "boundary_condition": ("fast_structural", "LENS: BOUNDARY CONDITION. Blind juror. Assume the inputs to this function are null, empty, unexpected types, or intentionally malformed. Does it fail gracefully?"),
  "telemetry": ("operator_safety", "LENS: TELEMETRY. Blind juror. Evaluate the observability of this slice. Are there sufficient logs or try/except blocks to easily diagnose a failure?"),
}
protocol = ('CRITICAL OUTPUT PROTOCOL: You are a strict deterministic evaluator in an autonomous fail-closed loop. '
  'Return exactly ONE valid JSON object as your ENTIRE response, no markdown fences, no preamble, no postscript: '
  '{"verdict": "pass" | "refuse", "lens": "<your lens>", "findings": ["[blocker|major|minor|info][behavior|test-gap] file:line claim"], '
  '"evidence": ["<command> rc=<n>" | "<path that exists>"], "reasoning": "<concise>"}. '
  'Tag every finding [blocker|major|minor|info][behavior|test-gap] file:line claim; an untagged finding refuses. '
  'Only a [blocker|major][behavior] finding with a reproduction blocks; a [test-gap] is recorded and never a new round. '
  'At most 10 findings; cite locations, do not quote code. Judge PRIOR_ADJUDICATIONS honestly. '
  'No resolvable evidence is VOID, never pass. A refuse halts the pipeline.')
body = open("envelope.txt", encoding="utf-8").read()   # the author-redacted envelope
for lens, (tier, preamble) in lenses.items():
    footer = protocol.replace("<your lens>", lens)   # the footer names the lens; the placeholder never reaches a model
    card = open(f"references/attributes/{lens}.md", encoding="utf-8").read()   # one card per juror
    open(f"prompt_{lens}.txt", "w", encoding="utf-8").write(f"{headers[tier]}\n\n{preamble}\n\n{card}\n\n{body}\n\n{footer}\n")
```

## The verdict

Strict machine-parseable JSON, one object, no prose:

```json
{"verdict": "pass" | "refuse", "lens": "<lens>",
 "findings": ["[blocker|major|minor|info][behavior|test-gap] file:line claim"],
 "evidence": ["<command> rc=<n>", "<path that exists>"], "reasoning": "..."}
```

- LAND BAR: the clean-code gauntlet runs ONCE per candidate, BEFORE any grade. A reviewer judges one thing: does the shipped code do the wrong thing. Tag every finding `[severity][behavior|test-gap] file:line claim`. Only a `[blocker|major][behavior]` finding with a reproduction blocks. A reviewer's own extra mutants and every missing-test finding are `[..][test-gap]`: recorded in the land receipt, never a new round. An untagged finding refuses under any verdict, so the protocol above teaches the tag.
- A juror that ANSWERED badly (garbage, non-JSON, refusal text, a verdict that is not
  exactly pass or refuse) counts as **refuse**; a juror that NEVER answered on any rung
  (transport failure, unreachable) is a **hold**: re-seat it via
  [fleet-ladder](../fleet-ladder/SKILL.md), never a silent pass. One shot per answering
  juror per round — no retries. A harness juror whose run changed repository bytes is
  voided (a hold).
- **A pass without resolvable evidence is VOID, never PASS.** The convener checks
  every `evidence` entry before counting the vote: each cited path must exist
  (`test -e`), each cited command must carry its exit code, and the artifact must
  be one the envelope carried or a read-only re-run can reproduce. An empty
  `evidence` list, or one entry that does not resolve, voids the verdict. A VOID
  is not a refuse and not a pass: fix the envelope and re-seat a fresh juror.
- A bare pass with zero findings but resolvable evidence is a **low-information vote**. It
  counts, but never as the only proof — two bare passes do not outrank one detailed
  refuse. A strong pass names what it checked.
- **A pass that lists a `[blocker][behavior]` or `[major][behavior]` finding is not a pass.** It is
  self-contradictory and fails closed to refuse, naming the severity that contradicted
  it. A juror that says "pass" while reporting a deployment-halting failure was reaching
  the lander as a clean seat before this rule.
- **A verdict for a lens other than the one seated is refused**, naming both lenses.
  Filing a juror's answer under the question it was asked — instead of the one it
  answered — hid the mismatch in a raw field nobody read.
- Take the LAST JSON object in the reply that carries a `verdict`; strip code fences;
  anything else fails closed to refuse — including a reply that is not text and a
  `findings` value that is not a list of strings (a malformed pass is not a pass).
- A fused seat records both verdicts: the primary's and the verifier's, with the
  verifier's findings prefixed `[verifier:<model>]`, plus `verified: true|false`.
  Count the unverified seats in the summary and print them on the console line.
  An UNVERIFIED optional verifier is provenance, not automatic HOLD: the local
  primary verdict stands on its own evidence when the task contract does not
  require the verifier. Only a verifier the task contract actually requires is
  HOLD when absent — never zero, never a silent pass on a missing required vote.
- **The out directory is owned before it is swept.** A filename shape (`summary.json`,
  `verdict_*.json`) is not ownership. The organ stamps a directory it claims; a directory
  holding those shapes WITHOUT the stamp is refused — the files and the remedy named,
  nothing deleted. A directory holding only someone else's unrelated files was never at
  risk and is not blocked: friction bought with nothing.
- **One lens blowing up never discards the verdicts already paid for.** Every seat failure
  — not only a ladder error — is recorded per lens, and verdicts, seats, and the summary
  are written BEFORE the run raises.
- **Mutation evidence names a rewritten file.** A juror that writes into an ALREADY-dirty
  file must appear in `changed_paths`; a set difference of dirty paths leaves that list
  empty while the fingerprint still voids the verdict — the guard bites, the evidence lies.
- **Everything the organ writes is owner-only (0600).** Prompts carry the whole candidate
  diff; verdicts carry raw model output.
- **A spilled local model is unloaded only by its LAST holder.** Lenses seat concurrently
  and two can share a card; the first to finish must not pull the model out from under a
  seat still mid-call. Hold a lease per (host, model); report the spill either way.
- Every convene carries a `run_id`: sweep only the files the tribunal owns from the
  out dir first, stamp the id on every verdict, and write `summary.json` last and
  atomically — it is the completion marker. A config defect on a proven rung halts
  LOUD with the finished seats' evidence on disk and the error in the summary.
- The artifact IS the bound diff, byte for byte: the receipt hashes exactly what the
  jurors read (`git diff --binary base...candidate`); a mismatch refuses before any
  juror is paid. Default author aliases come from repo truth (the repo's git identity
  and the candidate's author), never from a flag someone has to remember.

## The loop

1. Red first: commit the failing contract test BEFORE the fix is built, and record
   that commit. The builder may not touch the test ([red-first](../red-first/SKILL.md)).
2. Build to green.
3. Run sniper-testing, then the clean-code-gauntlet, on the CURRENT files, and build
   the envelope from those files plus that evidence.
4. Seat the eight jurors by tier, one attribute card each, excluding the authoring execution that built
   ([fleet-ladder](../fleet-ladder/SKILL.md) resolves what is live; the authoring
   execution that built is recorded as provenance and excluded, and a same model,
   rung, or family reviewer in a fresh, author-disjoint session is always allowed). Seat them in parallel; local cards
   serialize themselves.
5. The deep-state jurors also verify, not just read: the new tests pass; the regression
   suite is no worse than baseline; and a fake-green check — a test that SHOULD fail
   (the bug re-introduced) does fail. A fake green is a refuse.
6. On any refuse: EVERY finding (blocker, major, and minor) becomes a NEW failing
   test that fails for the finding's real reason. Fix it. Rebuild the envelope on the
   revised files, carrying the adjudications. Re-convene ALL jurors. A verdict on stale
   files is no verdict.
7. Land only on unanimous pass — all eight, each with resolvable evidence. Minor findings raised in the final round
   are closed too, never deferred — "fixed the blockers, minors later" is the exact
   leak this skill exists to stop. A finding ends FIXED or refuted with recorded
   evidence, never parked.

## Hard rules — any one broken voids the grade

- The builder never grades its own work: not the same authoring execution, not
  the same session that saw the builder's conversation, not the same context
  that inherited it. A fresh, author-disjoint session is the floor — same model,
  rung, or family in a fresh session is always allowed.
- The verifier, when one is fused with a primary, runs in a fresh session that
  never continues the author's execution; a verifier that does continue it
  holds instead.
- A verdict without resolvable evidence is VOID. Landing on a VOID voids the grade.
- **A juror refusal is only as good as the envelope.** Before writing a test from
  a finding, verify the finding against the actual files. A finding about code the
  envelope never carried means fix the envelope, not the code.
- Measure convergence on NEW findings per round, not the raw total. New findings
  flat or growing two rounds running: stop and escalate to the human. Never grind.
- Never weaken or edit the failing tests to reach a pass. Jurors verify the test
  files are unchanged since the red commit.
- **A survivor is a claim; a green proof is a claim.** Re-run every reported mutation
  survivor by hand, in an isolated tree, with a ceiling that outlives the box's load. A
  timed-out run is not a survivor; a collection error is not a kill; a summary grep that
  matches nothing is not a pass. Every verdict path in a proof harness must be able to
  say INVALID, and a harness whose no-mutation baseline is not clean green refuses to
  emit verdicts at all. Five different harness lies were caught in one night; each one
  made the work look more finished than it was.
- A unanimous pass opens the gate; it is not the finish. Land, then prove the
  capability live on the real surface. Green without live proof is not done.

## Works well with

- [red-first](../red-first/SKILL.md) — the failing contract, committed before the builder runs.
- [sniper-testing](../sniper-testing/SKILL.md) — runs first; real side-effects, scoped runs, no mock theater.
- [clean-code-gauntlet](../clean-code-gauntlet/SKILL.md) — runs second; its CRAP and mutation numbers are juror evidence.
- [seam-engineering](../seam-engineering/SKILL.md) — fix the class, sweep siblings, land a guard.
- [repair-loop](../repair-loop/SKILL.md) — the build loop this tribunal grades.
- [fleet-ladder](../fleet-ladder/SKILL.md) — resolves each tier to a live rung, cheapest first.
- [blind-eval](../blind-eval/SKILL.md) — the lighter keep-or-revert gate when the question is taste, not defects.

> Scaffold credit: Matt Pocock, grill-me / grilling (mattpocock/skills, MIT). The
> blind author-disjoint tribunal design, the eight lenses, and the per-lens
> routing are BACKS AIOS.
