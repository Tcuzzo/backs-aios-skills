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
  - finding_id: 在重试、工作者和文字变化间保持稳定的身份
    owner: 当前调查或修复负责人
    symptom: 已观察行为，而非其解释
    producer_consumer: 调查追踪到的真实边界
    acceptance_surface: 源码 fixture | 已安装运行时 | 操作者路径
    revision_or_deployment: 观察所对应的确切身份
    evidence: 所断言谓词的证据位置和摘要
    root_cause: 已证明原因，或未知并注明缺失观察和下一条区分性探针
    next_check: 具体谓词、命令或实况行动
    predecessor: 冲突要求关联后继时的前一个终态 finding ID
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
