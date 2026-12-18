<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reflex-seam-dark.svg">
  <img alt="The Reflex Seam. On the left, a deterministic runtime owns state, files, rules and tests. On the right, a model judgment kernel owns inference, policy, reversibility and priority. A jagged seam runs between them. Decision signals cross from the model to the runtime, and state updates cross back. An unpermitted state change is refused out loud." src="assets/reflex-seam-light.svg">
</picture>

# BACKS AIOS Skills

**Read this in:** [Espanol](i18n/es/README.md) · [Portugues (BR)](i18n/pt-BR/README.md) · [Francais](i18n/fr/README.md) · [Deutsch](i18n/de/README.md) · [Hindi](i18n/hi/README.md) · [Simplified Chinese](i18n/zh-CN/README.md) · **Home:** [tcuzzo.github.io](https://tcuzzo.github.io/)

**The model decides. The runtime owns state, files, and rules — and if the model
reaches for state it does not own, the system fails loud instead of guessing.**

That line is the **Reflex Seam**, and this pack is how you install it on an agent you
already use. The grounding hook delivers the actual Optimus, human-calibration,
and Build Flow bodies at session start. A missing body produces a visible diagnostic;
the hook does not deny tools or invent a successful loading receipt.

This pack is that discipline pulled out of a running agent platform and rebuilt as
plain markdown: **63 source skill folders, 8 named plays, 15 command entry points.** Any agent can
load them. Claude Code, Codex, Cursor, OpenCode, or a bare API loop.

Two of the skills are the load-bearing ones. **No mock theater** — a test that passes
while the thing is broken is a lie, so tests assert real side effects. **Builder is not
grader** — the failing test comes first, and something that did not write the code has
to pass it. Both are in here as skills you can fire by name.

Prefer pictures? Start with the [Visual guide](docs/FLOWCHARTS.md) for the complete
skill map and the boot, build, repair, grading, parallel-work, and decision loops.

## Build Flow and operator awareness

[Build Flow](skills/backs-build-flow/SKILL.md) keeps one task owner from the current
request through verification and requested delivery. It reuses enough context to
act, selects skills for a purpose and exit, and carries the same bounded RED/GREEN
allowance through scoped lint, type checks, tests and the clean-code gauntlet.
Absorb owns adoption; REA returns discovery or verification evidence to its caller.

The workflow is model agnostic. One capable configured model may fill builder,
writer and reviewer roles in separate executions. Independent review requires a
fresh context without the author's conversation; it does not require a different
model, provider or family. Candidate panels are optional and share the task budget.

[Operator Essence](skills/operator-essence/SKILL.md) stores evidence-backed awareness
in the current operator's private file. It combines confirmed preferences,
qualitative examples, quantitative counts with denominators, uncertainty and
counterexamples. A missing file triggers one available insights workflow or an
explicit supplied-evidence fallback; sparse evidence stays provisional while work
continues. The public plugin includes the method and validator, never a person's
profile. Intent compilation interprets the request; intent deduction resolves real
remaining choices inside it.

The source has **63 skill folders**, including **3 compatibility aliases** and
**8 command adapters**; each locale mirrors **55 non-command folders**. Distributed
canonical bundles remove alias folders where the host would discover duplicate
names. See [release 0.9.5](docs/releases/0.9.5.md) for the integration and verification,
[release 0.9.6](docs/releases/0.9.6.md) for the model-agnostic clarification,
[release 0.9.7](docs/releases/0.9.7.md) for native Codex Build Flow continuation,
[release 0.9.8](docs/releases/0.9.8.md) for the public evidence bridge and the
honest-expectations README, [release 0.9.9](docs/releases/0.9.9.md) for the canonical
`blind-spot` skill, [release 0.9.10](docs/releases/0.9.10.md) for root-cause ledger
amendments, [release 0.9.11](docs/releases/0.9.11.md) for the unified extension
contract, [release 0.9.12](docs/releases/0.9.12.md) for GPU co-residency,
9-axis design clarity, attribute-card tribunal reviews, and privacy hardening, and
[release 0.9.13](docs/releases/0.9.13.md) for a gate that stays quiet once a session is grounded.

## What this does

It gives an agent a floor. You say a trigger word, the matching discipline loads, and
the agent follows numbered steps with hard rules that fail the skill if broken. You do
not have to know how any of it was built. You say "repair loop" and the loop runs.

## Why it exists

This pack exists for the people who would otherwise be priced out of elite agent
results — coders, designers, and builders who are not platform engineers.

The bet is simple: **a small model inside a strong harness beats a big model running
loose.** Everything deterministic belongs to the harness — gates, tests, hooks,
budgets. The model's reasoning gets spent only where reasoning is the only tool that
works: judgment, design, reading what a human actually meant.

That split is what makes the pack model-equalizing. The harness does the heavy lifting,
so the model tier stops deciding the outcome.

Three beliefs run through every file here.

**Programmed, not prompted.** The agent communicates plainly and refuses bad moves
because those properties are engineered in as structural rules — hooks, gates, tests —
not suggested in a prompt. A rule an agent must remember fails exactly when the agent is
busiest. So the rules that matter live where forgetting is impossible.

**Machines do not think — they distill.** Give a model nothing real to work from and it
compresses thin air into a confident wrong answer. Give it the right context and it gets
it right. What we call reasoning is distillation over context. That is why skills exist:
a skill is the context an agent reasons *with* while reasoning *about* a thing.
Reasoning without research is hallucination.

**Reason only where reasoning is the only tool that works.** Everything else is the
harness's job.

## What this pack does not include

Fair expectations, up front. This pack is the portable layer of a bigger
platform, and the platform is not here. If you buy this pack expecting the
full behavior, you will be disappointed. Here is exactly what is missing.

- **No running platform underneath.** There is no server, no database, no
  scheduler, no daemon holding your state. Every file here is markdown your
  agent reads.
- **No memory that carries across sessions.** The pack cannot file a lesson for
  tomorrow or wake the next session up with today's context. That lane lives
  in your repo, not here.
- **No model router and no budget ledger.** The pack routes by discipline, never
  by a hardcoded model name. Choosing a live model, staying inside a budget, and
  failing loud when the pool is dry are yours to run.
- **No proof engine.** Nothing here measures your agent for you. The contract
  that a verdict needs current evidence is written down; enforcing it is a
  harness you build or a gate you install.
- **No isolation between the builder and the reviewer** unless your host can
  start a session without the author's context. Where it cannot, this pack says
  so rather than pretending.
- **No coordination between agents.** No board, no lanes, no heartbeat, no
  hand-off between parallel workers. The leap protocol fans work out; the
  reconciliation spine is yours.
- **No live-surface proof.** Your agent's real surface — the screen the human
  types in — is yours to drive. A green test on a proxy is not a proof, and
  this pack will not pretend otherwise.

## What you bring to get the same behavior

The pack is the discipline. Six organs make that discipline real, and every one
of them is cheap to build:

1. **A gate the agent cannot talk its way past.** A hook, a pre-tool check, a
   wrapper script. Without one, every rule here is a suggestion the agent can
   forget at exactly the moment it is busiest.
2. **A red test you actually run.** Write it, commit it, watch it fail for the
   reason you claim, then let the builder make it green without touching it.
3. **A real side effect to assert.** A file on disk, a row read back from the
   real database, a real payload in a real DOM. Mocking the thing you claim to
   prove is the one failure mode that survives a green suite.
4. **A way to start a fresh session.** Independence is a property of the
   runtime. If your host can only continue a conversation, the reviewer is not
   independent and the report must say so.
5. **A lessons file the next session reads before it plans.** One file, in the
   repo. It is the cheapest capability in this whole list and it compounds.
6. **A bounded loop with a checkpoint.** Retries, workers, review rounds and
   hand-offs share one budget. When it runs out, checkpoint and escalate
   instead of continuing quietly.

A real surface to prove on is the seventh, and it is not optional: the human's
own screen or command is where "done" is real.

## How it fits

These skills are the portable layer of **BACKS AIOS**, an agent platform built by
[Tcuzzo](https://github.com/Tcuzzo) — a graph-indexed, gate-enforced system where the
harness, not the model, holds the discipline. The full system (its memory design, its
model-behavior profiles, its code graph) is not in this pack.

Two agents built on the same seam, both public:

- **[HydraAgent_public](https://github.com/Tcuzzo/HydraAgent_public)** — a local coding
  and ops agent.
- **[bucks](https://github.com/Tcuzzo/bucks)** — a paper-first trading agent, where the
  seam is the difference between a bad answer and a real loss.

The skills stand alone on any agent. The bigger your agent's autonomy, the more the
floor pays for itself.

## Quick start

### Option 1 — every local coding agent

    git clone https://github.com/Tcuzzo/backs-aios-skills.git ~/backs-aios-skills
    cd ~/backs-aios-skills && ./install.sh --target all

This registers the pack for Codex, Cursor, OpenCode, and Claude Code without
rewriting any skill body. It installs the Cursor full plugin and hook, the OpenCode
commands and ESM adapter, Claude Code user skills with no duplicate commands and no
hook, and Codex/portable skill files plus the command-skill adapters. It does not
install the Claude Code marketplace plugin or hook. The explicit gate loader is a
script inside the managed runtime, not a separately installed command.
Windows uses `install.ps1 -Target all`.

### Option 2 — Claude Code plugin

    /plugin marketplace add Tcuzzo/backs-aios-skills
    /plugin install backs-aios

Then type `/optimus` to boot the floor. The skills load, the play commands become
available, and the grounding hook ships enabled (kill-switch: `AIOS_GATE=off`).

### Option 3 — one host or a portable Agent Skills root

Use `./install.sh --target codex|cursor|opencode|claude|portable`, then say the
trigger words. On Codex or any host without a native skill event, run the explicit
gate loader to arm the session:

```bash
node "$HOME/.local/share/backs-aios/current/hooks/aios_gate.js" --load backs-aios:optimus
```

Exact discovery paths, project-local installs, Windows commands, and update steps are
in [INSTALL.md](INSTALL.md).

| When you want... | Say... |
| --- | --- |
| Something broke | "repair loop" |
| Build a feature | `/elite-build` (plugin) or read `plays/elite-build.md` (manual) |
| Is this good enough to ship? | "clean code gauntlet" |
| Check my work, blind | "blind tribunal" |
| I'm lost — what next? | "wayfinder" |
| The ask is vague prose | "prose is the spec" |
## How it works

- **Skills** are single disciplines. Each one has trigger words in its description,
  numbered steps, hard rules that fail the skill, and links to the skills it pairs
  with. One file each: `skills/<name>/SKILL.md`.
- **Plays** are named combos. A play fires skills in a set order and lists the hard
  gates that block a landing. One file each: `plays/<name>.md`. Every play's
  wireframe marks a **Lord of the Loop** — the loop owner who drives iteration
  until the landing gate is green; the role is defined in
  [NAMING.md](NAMING.md#lord-of-the-loop).
- **Commands** are the 15 action entries that load a play or skill and run it.
  Cursor receives native slash commands from `command-adapters/`. OpenCode receives
  the same native commands plus the `~/.config/opencode/plugins/backs-aios.js` ESM
  adapter, which forwards `tool.execute.before` and `tool.execute.after` events to
  the shared JavaScript gate evaluator. Claude Code, Codex, and Agent Skills
  runtimes use the canonical skills and receive the equivalent progressive adapters
  from the eight command-named folders in `skills/`, because Codex plugins ingest
  skills rather than command files. `optimus` and `design-taste` already serve both
  roles.
- **Native manifests** preserve each host's richest supported surface:
  `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, and
  `.cursor-plugin/plugin.json`. OpenCode reads the canonical skills and native
  commands directly from its user configuration roots, and its adapter is installed
  separately by `install.sh` and `install.ps1`.
- **The naming convention** (why skills are noun phrases, commands are verbs, and
  the floor is law) is in [NAMING.md](NAMING.md).
- **Effort stamps** — every skill's one-line cost claim (free / light / heavy) and
  every play's closing Weight line are decoded in [NAMING.md](NAMING.md#effort-stamps).
- **Visual guide** — the complete skill map and core loops are in
  [FLOWCHARTS.md](docs/FLOWCHARTS.md), with text versions for terminals and screen
  readers.
## The flow

Every mission runs the same loop. **Boot, turn, burn, learn.** The turn sharpens
the roster before the burn uses it, and the learn step files what the mission
taught so the next turn starts sharper. The
[visual guide](docs/FLOWCHARTS.md) has the full map of every loop below.

```mermaid
flowchart TD
  accTitle: The mission flow
  accDescr: A mission boots the harness, then turns the roster with a blind tribunal and an absorb pass, burns the mission with a red contract and an independent grade, and files the lesson back so the next mission starts sharper.

  MISSION["Mission arrives"] --> BOOT["Boot: harness, floor, human profile"]
  BOOT --> TURN

  subgraph TURN["TURN - sharpen the roster before the work"]
    T1["Essence and lessons"] --> T2["Play dispatch"]
    T2 --> T3["Blind tribunal on plan and design"]
    T3 --> T4["Three questions"]
    T4 --> T5["Absorb missing skills, upgrade current skills"]
  end

  TURN --> BURN

  subgraph BURN["BURN - run the mission on the upgraded kit"]
    B1["Red contract test, committed"] --> B2["Build"]
    B2 --> B3["Sniper tests and quality gauntlet"]
    B3 --> B4["Independent blind grade"]
    B4 --> B5["Land, prove on the real surface"]
  end

  BURN --> LEARN

  subgraph LEARN["LEARN - feed the next mission"]
    L1["File the lesson"] --> L2["Upgrade the skill that missed it"]
  end

  LEARN --> MISSION
```

Text version, if the diagram does not render:

1. **Boot.** Load the harness, the numbered floor, and the human's profile.
2. **Turn.** Read the essence and the lessons. Dispatch the play. Blind-tribunal
   the plan and the design. Answer the three questions. Absorb any skill the
   mission showed you were missing, and upgrade the skills the mission showed
   you were stale.
3. **Burn.** Commit the red contract first. Build. Run the tests that cover what
   you touched. Let an independent reviewer grade it. Land it and prove it on
   the real surface.
4. **Learn.** File the lesson. Upgrade the skill that missed it. The next
   mission starts from a sharper roster.

The turn and the burn are the same loop run twice — the turn sharpens the kit,
the burn uses it, and the learn step is what makes the next turn sharper than
the last.

## Proof it works

Run the pack's own suite:

```bash
git clone https://github.com/Tcuzzo/backs-aios-skills.git
cd backs-aios-skills
python3 -m pip install -r tests/requirements.txt
python3 -m pytest tests -q
```

No number is quoted here on purpose. A test count in a README is a thing you cannot
check, and this file does not ask you to trust it. Two things you *can* check: the command
above, on your own machine, and [`.github/workflows/ci.yml`](.github/workflows/ci.yml) —
every push runs that exact command on two Python versions, plus a parse check on both
installers and the benchmark, and `node --check` on both shipped hooks. Read the
workflow, then look at the Actions tab.

The tests are not decoration: `tests/test_pack_contract.py` reads every real `SKILL.md` on disk and
fails if a skill is missing its trigger words, steps, or hard rules.
`tests/test_gate_compatibility.py` exercises the actual gate evaluator.
`tests/test_visual_docs.py` checks the flowcharts against the skills they claim to draw.

**No mock theater.** These tests read real files and run the real evaluator. That is
the same bar [sniper-testing](skills/sniper-testing/SKILL.md) sets for your work: run
only the tests covering what you touched, and never trust a green that mocks the thing
it claims to prove.

**Builder is not grader.** [red-first](skills/red-first/SKILL.md) commits a
proven-failing test before the build starts, and the builder may not touch it.
[blind-tribunal](skills/blind-tribunal/SKILL.md) puts the change in front of eight
blind jurors, one lens each, routed by tier to the cheapest sufficient model.
The authoring execution that built is recorded as provenance and disqualified;
a same model, rung, or family juror in a fresh, author-disjoint session is
permitted where the configured runtime allows. Nothing here grades its own
homework.

## What breaks it

- **The hook is the enforcement, and it costs something.** See Performance below. If
  you disable the hook, you are back to a prompt asking an agent to behave.
- **`AIOS_GATE=off` is a kill-switch, not a zero-cost path.** It still spawns the hook
  process. True zero overhead means disabling the hook in `/hooks` or disabling the
  plugin.
- **A skill named is not a skill invoked.** Pasting a skill's text into a prompt is not
  running it. The trigger word loads the file; that is the mechanism.
- **Not every host has a native skill event.** On Codex and similar, you arm the
  session with the explicit gate loader — the command is in Quick start.

## The skills

| Skill | What it does |
| --- | --- |
| [absorb](skills/absorb/SKILL.md) | Adopt an existing open-source capability and re-engineer it as a native skill, instead of building a duplicate. |
| [blind-eval](skills/blind-eval/SKILL.md) | Judge a change on its merits with authorship hidden, then keep or revert. Only proven uplift lands. |
| [blind-tribunal](skills/blind-tribunal/SKILL.md) | Eight blind jurors grade the change, one lens each, routed by tier to the cheapest sufficient model. The authoring execution that built is recorded as provenance and disqualified; a same model, rung, or family juror in a fresh, author-disjoint session is permitted where the configured runtime allows. Every finding becomes a failing test. Loop until all pass. |
| [backs-build-flow](skills/backs-build-flow/SKILL.md) | Coordinate context, purposeful skill use, bounded execution and the requested finish. |
| [operator-essence](skills/operator-essence/SKILL.md) | Assess private operator evidence and pass relevant awareness without hardcoded priorities. |
| [bounded-loops](skills/bounded-loops/SKILL.md) | One mission budget across retries, workers, review rounds and handoffs; checkpoint on exhaustion. |
| [clean-code-gauntlet](skills/clean-code-gauntlet/SKILL.md) | A deterministic quality bar: sniper tests, the CRAP score (complexity x coverage), bounded mutation testing, then a light taste review. |
| [decision-bar](skills/decision-bar/SKILL.md) | One bar for every decision: only taste, vision, or destructive risk reach the human. Everything else executes. |
| [design-taste](skills/design-taste/SKILL.md) | Ship visual work that looks designed, not generated: design tokens first, screenshot critique, a hard accessibility gate. |
| [fleet-ladder](skills/fleet-ladder/SKILL.md) | Resolve the live model ladder: probe what is up, fall back in order, fail loud when the ladder is exhausted. |
| [fleet-dispatch](skills/fleet-dispatch/SKILL.md) | Answer a pack peer's dispatch request through the local fleet resolver and return the answer with its FLEET_RECEIPT; never pick a model by hand. |
| [gpu-dispatch](skills/gpu-dispatch/SKILL.md) | One model per GPU, no spill to system RAM, keep the card warm through the loop, unload at loop end. |
| [guided-steps](skills/guided-steps/SKILL.md) | Script the steps only a human can do (dashboards, credentials, secrets) stage by stage, capturing each value. |
| [human-calibration](skills/human-calibration/SKILL.md) | Build a profile of how this human thinks, decides, and wants to be spoken to, then steer the whole build through it. |
| [incident-closure](skills/incident-closure/SKILL.md) | "Fix it" means a full close (root cause with evidence, failing test, green, live proof), never a menu of options back at the human. |
| [intent-compiler](skills/intent-compiler/SKILL.md) | Read a human's natural language (dialect, metaphor, shorthand) as a full spec, then execute it whole. Every dialect is a valid grammar; the skill reads culture as context with its own internal logic, never as stereotype. |
| [invariant-floor](skills/invariant-floor/SKILL.md) | The numbered laws every autonomous change must satisfy before it lands. The floor the whole pack stands on. |
| [leap-protocol](skills/leap-protocol/SKILL.md) | Split big work into independently ownable balls, fan them to parallel builders in isolated worktrees, reconcile through one write spine. |
| [live-research](skills/live-research/SKILL.md) | A parallel research agent reads the live source (READMEs, docs, actual code) so reasoning grounds in what is really there, not memory. |
| [model-fusion](skills/model-fusion/SKILL.md) | A panel of models drafts in parallel, an independent judge picks, the winner is validated against the original intent. |
| [optimus](skills/optimus/SKILL.md) | Load the foundations and apply Build Flow. The existing hook delivers actual bodies without denying tools. |
| [human-voice](skills/human-voice/SKILL.md) | The no-degree bar: if reading it needs a degree, rewrite it. Keeps the full idea while it strips the machine tells. |
| [red-first](skills/red-first/SKILL.md) | Commit a proven-failing test before the build starts. The builder may not touch it. A grader verifies it never moved. |
| [repair-loop](skills/repair-loop/SKILL.md) | The full fix loop: ground in the floor, reproduce, red test, fix the class, verify on the real path, independent grade, land. |
| [repo-map](skills/repo-map/SKILL.md) | Walk the tree once, write one CODE_MAP.md at the repo root, and read the map before walking raw. The repo's shape is derived once, not every session. |
| [root-cause-first](skills/root-cause-first/SKILL.md) | No fixes without investigation. Reproduce on demand, instrument boundaries, trace the data backward to the source. |
| [seam-engineering](skills/seam-engineering/SKILL.md) | Fix the flaw class once at its shared primitive, sweep every sibling, land a guard that catches the next offender. |
| [session-handoff](skills/session-handoff/SKILL.md) | Compact a session into one flat file a brand-new agent can read cold and continue from. Secrets redacted. |
| [sniper-testing](skills/sniper-testing/SKILL.md) | Run only the tests that cover what you touched. Kill mock theater — tests that pass while the capability is broken. |
| [truth-audit](skills/truth-audit/SKILL.md) | Find out what is really running and what is really broken, read-only and proven by command, then hand off a repair spec any coder or agent can execute. |
| [turn-and-burn](skills/turn-and-burn/SKILL.md) | Run the mission loop: boot, turn the roster (essence, lessons, play, blind tribunal, three questions, absorb), burn the mission on the upgraded kit, then file the lesson so the next turn starts sharper. |
| [understanding-gates](skills/understanding-gates/SKILL.md) | Gate Design, Plan, Build, Test, and Ship with approve/revise/reject verdicts, so the build still matches the ask. |
| [wayfinder](skills/wayfinder/SKILL.md) | When lost, chart a decision map to the destination instead of parking a question on the human. |
## The plays

| Play | What it runs |
| --- | --- |
| [elite-build](plays/elite-build.md) | The master play for any build, fix, or uplift: read the intent, gate the plan, prove it red, build, test tight, grade blind, land live-proven. |
| [agent-builds](plays/agent-builds.md) | Building agents and services: deterministic primitives do the heavy lifting; the model reasons only where reasoning is the only thing that works. |
| [web-app-builds](plays/web-app-builds.md) | Web apps and sites with clean structure and a defended supply chain — dependency hygiene is the play, not an afterthought. |
| [design-taste](plays/design-taste.md) | UI that looks designed, not generated: split taste-making from implementation, set tokens first, give the agent eyes, gate on accessibility. |
| [grading-verification](plays/grading-verification.md) | Adversarial grading: a green result is a claim, not proof. The grader attacks, and the floor cannot be gamed. |
| [parallel-work](plays/parallel-work.md) | Fan work across agents without them trampling each other: one write spine, many readers. |
| [security-delivery](plays/security-delivery.md) | The ship gate for anything a customer or another machine will run. Safe by construction, not by memory. |
| [bughunt](plays/bughunt.md) | A bounded, parallel bug hunt: chart the map, fan out finders, verify every finding adversarially, close whole seams. |
## Performance

Do not take a millisecond figure in a README on faith. Measure it on your own machine:

```bash
bash tools/bench_gate.sh
```

That feeds the gate a real `PreToolUse` payload on stdin, the same way a host runtime
does, and prints the median wall time per call for three cases: armed on a file-edit
tool, armed on a read-only shell call, and with the `AIOS_GATE=off` kill-switch on. It
writes nothing outside a temporary directory.

Two things that benchmark will show you, and they are the point:

**The kill-switch is not free.** `AIOS_GATE=off` costs about the same as armed, because
spawning the hook process is most of the cost. True zero overhead means removing the
hook in `/hooks` or disabling the plugin — the environment variable cannot get you
there.

**The always-on token cost is the skill descriptions, not the skill bodies.** Full
bodies load only when a skill is invoked. Every skill carries an Effort stamp and every
play a Weight line, so the cost of a discipline is written down before you fire it.

On a plain repo the big lever is [repo-map](skills/repo-map/SKILL.md): with no index,
agents re-derive the repo's shape every session. Pay the walk once, then read the map.

The rest is argument, not measurement, and we will say so plainly: the discipline
removes more latency than the harness adds, because the real latency is wasted
iteration, not a hook that costs a few tens of milliseconds.

## Contributing

Same rules the pack teaches.

1. **Write the failing test first.** It has to fail for the reason you say.
2. **Then the change.** Smallest edit that turns it green.
3. **Do not grade your own work.** Something that did not write the change has to pass
   it. If a model reviews, the authoring execution that built cannot be the one
   that grades — a same model, rung, or family reviewer in a fresh,
   author-disjoint session is permitted where the configured runtime allows.
4. **No mock theater.** Assert the real side effect — a real file, a real evaluator run.
5. **Keep the credits intact.** Scaffold credits are not optional.

New skill? Read [NAMING.md](NAMING.md) first: skills are noun phrases, commands are
verbs, and the floor is law.

## Credit — the real repos, and what is original here

Composition and conversion by [Tcuzzo](https://github.com/Tcuzzo). This pack is
**[backs-aios-skills](https://github.com/Tcuzzo/backs-aios-skills)**. Some skills
carry scaffold credits for the published work they graft; those are noted inline
and collected in [NOTICE.md](NOTICE.md). Licensed [MIT](LICENSE). Contributions are
welcome — keep the credits intact.

**The people and projects this pack stands on, out loud:**

- **[mattpocock/skills](https://github.com/mattpocock/skills)** (MIT) — the
  wayfinder, blind-tribunal, root-cause-first, session-handoff, guided-steps and
  live-research skills were re-engineered from his scaffolds.
- **[obra/superpowers](https://github.com/obra/superpowers)** (MIT) — the
  test-first and systematic-debugging disciplines.
- **[anthropics/skills](https://github.com/anthropics/skills)** and the
  [Agent Skills format](https://agentskills.io/) — the SKILL.md convention this
  pack speaks.
- **[W3C Design Tokens](https://tr.designtokens.org/format/)** and
  **[WCAG 2.2](https://www.w3.org/TR/WCAG22/)** — the token format and the
  accessibility hard gate in design-taste.
- **[karpathy/autoresearch](https://github.com/karpathy/autoresearch)** (MIT) —
  the keep-or-revert discipline behind blind-eval.
- The CRAP metric (Savoia & Evans), Ousterhout's deep modules, ASD-STE100,
  UICrit and superdesign — the named sources behind the quality bar and the
  plain-language bar.
- Two sibling agents on the same seam, both public:
  **[HydraAgent_public](https://github.com/Tcuzzo/HydraAgent_public)** and
  **[bucks](https://github.com/Tcuzzo/bucks)**.

**What is original here.** Said plainly, with no hedging:

- **The harness invariants.** The numbered floor every autonomous change has to
  clear before it lands.
- **The blind, author-disjoint tribunal.** Eight lenses, one reviewer each,
  authorship hidden, reviewer-session provenance recorded, and every finding
  turned into a failing test.
- **The red-first tamper-proof contract**, and the rule that a green which mocks
  the seam under change is not a proof.
- **The reflex seam.** The model decides; the runtime owns state, files, and
  rules, and refuses out loud instead of guessing.
- **The turn-and-burn ritual and the blind-spot evidence contract.** A verdict is
  +1 only on complete, current evidence, and -1 with the reason otherwise.
- **The decision bar.** Only taste, vision, and destructive risk reach the human;
  everything else executes.
- **The leap protocol, the session rollover, operator essence, and the
  model-agnostic routing discipline** — never a model name hardcoded in a
  tracked file.

Where a skill grew out of someone else's scaffold, [NOTICE.md](NOTICE.md) names
the source, the license, and exactly what was taken, and the credit stays in the
skill file. Six skills were re-engineered from Matt Pocock's scaffolds; the
design wrapped around them is this pack's own.

## Support the build

BACKS AIOS skills are free and MIT licensed. If they save you time, you can
[buy me a coffee](https://buymeacoffee.com/cuzzothubot).
