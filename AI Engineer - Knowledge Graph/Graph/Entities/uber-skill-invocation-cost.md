---
type: kg-entity
kg_id: uber-skill-invocation-cost
entity_kind: metric
aliases: ["Uber cost per skill invocation"]
tags: ["kg/metric", "topic/agent-skills"]
---
# Uber cost per skill invocation

Difference between session totals before and after a call, including nested work.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **has metric** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-9981af5b2f75|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **records** this entity · description · calculation = Subtract pre-call from post-call session totals and aggregate daily; include skill loading, follow-on turns and nested calls. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-fc6afca0b379|How Uber Evals 1 Million Agent Skill Invocations a Month]]
