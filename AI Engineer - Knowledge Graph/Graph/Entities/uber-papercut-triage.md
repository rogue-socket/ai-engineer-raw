---
type: kg-entity
kg_id: uber-papercut-triage
entity_kind: step
aliases: ["Group and triage skill reports"]
tags: ["kg/step", "topic/agent-skills"]
---
# Group and triage skill reports

Select an actionable cluster and find its root cause.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-repair|Apply targeted fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-715e298d7340|How Uber Evals 1 Million Agent Skill Invocations a Month]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · condition = Evaluation or review exposes further issues. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-87a5168c9136|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-5eb477535ea7|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-log|Record structured friction]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-54a0230175df|How Uber Evals 1 Million Agent Skill Invocations a Month]]
