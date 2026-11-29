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
  - finding_id: stabile Identität über Wiederholungen, Worker und Textänderungen
    owner: aktueller Untersuchungs- oder Reparaturverantwortlicher
    symptom: beobachtetes Verhalten, nicht seine Erklärung
    producer_consumer: tatsächlich untersuchte Grenze
    acceptance_surface: Quell-Fixture | installierte Laufzeit | Operator-Pfad
    revision_or_deployment: genaue Identität, für die die Beobachtung gilt
    evidence: Fundstelle und Digest für das behauptete Prädikat
    root_cause: bewiesene Ursache oder unbekannt plus fehlende Beobachtung und nächste unterscheidende Probe
    next_check: konkretes Prädikat, Kommando oder Live-Handlung
    predecessor: frühere terminale Fund-ID, falls Konflikt einen verknüpften Nachfolger erfordert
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
