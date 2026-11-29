# One execution packet

Keep this record in the task's existing authorized state surface. For a strict
read-only review, return it in the response. A handoff does not widen permissions.

```yaml
objective: requested result and observable acceptance
task_mode: build_fix | read_only_review | investigate | resume_deliver
integration_owner: current writer or coordinator
target: verified repo/worktree/runtime and relevant caller/consumer path
base_sha: verified commit before task changes
candidate_sha: verified current commit; list pending work separately
preserve: unrelated edits, sealed RED files, compatibility requirements
authorization: scope already granted; actual unresolved external boundary
operator_awareness:
  source: private essence path or supplied evidence reference
  status: grounded | provisional | unavailable
  slice: relevant observation, evidence, adaptation, uncertainty
mission:
  mission_id: persistent identity across workers and resumes
  deadline: explicit wall-clock stop point
  attempts_remaining: shared remaining allowance
  inner_round_limit: declared before the current episode
  resources_remaining: measured tokens/cost/calls or explicitly unavailable
skills: relevant body/source, purpose, evidence to return, exit condition
findings:
  - finding_id: identité stable entre reprises, workers et changements de texte
    owner: responsable actuel de l'investigation ou de la réparation
    symptom: comportement observé, pas son explication
    producer_consumer: frontière réelle tracée par l'investigation
    acceptance_surface: fixture source | runtime installé | route opérateur
    revision_or_deployment: identité exacte concernée par l'observation
    evidence: localisateur et digest du prédicat affirmé
    root_cause: cause prouvée, ou inconnue plus observation manquante et prochaine sonde discriminante
    next_check: prédicat, commande ou action live concrète
    predecessor: ancien ID terminal si un conflit exige un successeur lié
evidence:
  red: failing behavior command, revision, output, sealed file hash
  green: scoped lint/type/test commands, revision, results
  quality: measured gauntlet evidence and remaining gates
  delivery: actual artifact/runtime/revision verification
outcomes:
  source: pending | satisfied | failed | unavailable
  review: pending | satisfied | failed | unavailable
  published: pending | satisfied | failed | unavailable
  installed: pending | satisfied | failed | unavailable
  live_acceptance: pending | satisfied | failed | unavailable
unknowns: decision-relevant gaps and unavailable tooling
next_action: concrete action and owner
```

Do not paste full histories, credentials, or other operators' profiles. A skill
receipt proves delivery of a body, not execution of its method. Revalidate stale
revision/runtime facts rather than rebuilding all context. The receiving worker
acknowledges remaining budget and ownership; it cannot silently replenish either.
