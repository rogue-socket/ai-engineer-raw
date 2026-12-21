---
type: kg-entity
kg_id: uber-papercut-eval
entity_kind: step
aliases: ["Evaluate revised skill"]
tags: ["kg/step", "topic/evaluation", "topic/agent-skills"]
---
# Evaluate revised skill

Run tests and review behavior in known failing cases.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-skill-eval-suite|Uber skill evaluation suite]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-6274a51d0f5b|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-approve|Approve and publish validated fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · condition = Revised behavior satisfies evaluation and review. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-15b92401cf83|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-triage|Group and triage skill reports]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · condition = Evaluation or review exposes further issues. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-87a5168c9136|How Uber Evals 1 Million Agent Skill Invocations a Month]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-1913b4a42257|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-repair|Apply targeted fix]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/uber-papercut-feedback-loop|Uber papercut feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-ea78e36686de|How Uber Evals 1 Million Agent Skill Invocations a Month]]
