---
type: kg-entity
kg_id: uber-papercut-feedback-loop
entity_kind: process
aliases: ["Uber papercut feedback loop"]
tags: ["kg/process", "topic/agent-skills"]
---
# Uber papercut feedback loop

Use agent observations and human PR review to prioritize, fix and retest recurring skill friction.

## Outgoing

- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-resolution-results|Uber papercut resolution observations]] · reported · example defect types = ['shared temporary state', 'time-unit mismatch', 'incorrect defaults', 'unbounded retry'] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-6cc2ea711ab3|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-approve|Approve and publish validated fix]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-a554611b0314|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-1913b4a42257|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-log|Record structured friction]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-5996c88093a7|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-repair|Apply targeted fix]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-7476d70175b9|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-triage|Group and triage skill reports]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-5eb477535ea7|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-log-papercut|Uber log-papercut skill]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-7d94b446fe59|How Uber Evals 1 Million Agent Skill Invocations a Month]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-fawkes|Uber Fawkes]] **supports** this entity · description · signals = Acceptance, comments and iteration by human reviewers. Rejected or blocked PRs re-enter evals. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-57e7f0ab2968|How Uber Evals 1 Million Agent Skill Invocations a Month]]
