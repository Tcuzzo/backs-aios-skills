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
  - finding_id: identidade estável entre retries, workers e mudanças de texto
    owner: responsável atual pela investigação ou reparo
    symptom: comportamento observado, não sua explicação
    producer_consumer: fronteira real rastreada pela investigação
    acceptance_surface: fixture de fonte | runtime instalado | caminho do operador
    revision_or_deployment: identidade exata à qual a observação se aplica
    evidence: localizador e digest do predicado afirmado
    root_cause: causa comprovada, ou desconhecida mais observação ausente e próxima sonda discriminante
    next_check: predicado, comando ou ação ao vivo concretos
    predecessor: ID terminal anterior quando conflito exige sucessor vinculado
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
