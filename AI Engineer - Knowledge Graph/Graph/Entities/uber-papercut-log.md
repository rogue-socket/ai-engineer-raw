---
type: kg-entity
kg_id: uber-papercut-log
entity_kind: step
aliases: ["Record structured friction"]
tags: ["kg/step", "topic/agent-skills"]
---
# Record structured friction

Capture a surprising failure and look up existing workarounds.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-log-papercut|Uber log-papercut skill]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-111950798e3c|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-triage|Group and triage skill reports]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-54a0230175df|How Uber Evals 1 Million Agent Skill Invocations a Month]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-5996c88093a7|How Uber Evals 1 Million Agent Skill Invocations a Month]]
