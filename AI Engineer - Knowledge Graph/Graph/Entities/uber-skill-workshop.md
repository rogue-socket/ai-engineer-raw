---
type: kg-entity
kg_id: uber-skill-workshop
entity_kind: implementation
aliases: ["Uber Skill Workshop"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Uber Skill Workshop

Tool compiles skill implementations and evaluations from intent and shows per-skill usage measures.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-spec|Uber spec.md skill intent]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-0c6af4e66c9d|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-telemetry|Uber skill usage telemetry]] · description · dashboard = Authors see twelve usage and quality measures. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-dc853eebbd36|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-invocation-cost|Uber cost per skill invocation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-9981af5b2f75|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · description · scope = Recompile prompt and test cases when model or harness changes while preserving intended outputs and prohibited actions. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-7be4e23aaaf6|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-invocation-cost|Uber cost per skill invocation]] · description · calculation = Subtract pre-call from post-call session totals and aggregate daily; include skill loading, follow-on turns and nested calls. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-fc6afca0b379|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-smell-linter|Uber skill code-smell linter]] · description · checks = ['one objective per step', 'concrete action and outcome validation', 'specific recovery table'] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-9dde368ce50f|How Uber Evals 1 Million Agent Skill Invocations a Month]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-agent-skills-article|How Uber Evals 1 Million Agent Skill Invocations a Month]] **proposes** this entity · proposal · next = ['skill canaries and A/B testing', 'per-model compilation', 'trace indexing', 'proactive recommendations', 'unified task router'] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-2c1934345914|How Uber Evals 1 Million Agent Skill Invocations a Month]]
