---
type: kg-entity
kg_id: uber-skill-telemetry
entity_kind: artifact
aliases: ["Uber skill usage telemetry"]
tags: ["kg/artifact", "topic/agent-skills"]
---
# Uber skill usage telemetry

Versioned operator and agent invocation records without prompt or file contents.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-marketplace|Uber agent skill marketplace]] **records** this entity · description · mechanism = OpenTelemetry hooks at session or tool events. · data policy = Retain skill, version and invoker class. No prompt text or file contents. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-d65ad64e63c0|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-workshop|Uber Skill Workshop]] **consumes** this entity · description · dashboard = Authors see twelve usage and quality measures. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-dc853eebbd36|How Uber Evals 1 Million Agent Skill Invocations a Month]]
