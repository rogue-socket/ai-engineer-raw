---
type: kg-entity
kg_id: uber-papercut-repair
entity_kind: step
aliases: ["Apply targeted fix"]
tags: ["kg/step", "topic/agent-skills"]
---
# Apply targeted fix

Repair the skill or underlying utility where evidence supports a change.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-eval|Evaluate revised skill]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-ea78e36686de|How Uber Evals 1 Million Agent Skill Invocations a Month]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-7476d70175b9|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-triage|Group and triage skill reports]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-715e298d7340|How Uber Evals 1 Million Agent Skill Invocations a Month]]
