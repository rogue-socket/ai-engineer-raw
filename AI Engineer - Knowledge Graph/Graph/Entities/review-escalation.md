---
type: kg-entity
kg_id: review-escalation
entity_kind: step
aliases: ["Review escalation"]
tags: ["kg/step", "topic/verification"]
---
# Review escalation

Bring a person into the quality loop when verification fails or judgment is required.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] **triggers** this entity · recommendation · condition = An automated guardrail can no longer dispose of the issue or the issue needs human judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-15ffcc1e6b5a|Agentic Code Quality]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/coyle-escalate-tool-result|Escalate unsafe or uncertain tool use]] **triggers** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/coyle-agentic-ontologies#^a-04b70334ad95|Why Agentic Systems Need Ontologies]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-escalate|Leave unresolved work for a person]] **triggers** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-0fb923b253bf|Loop Engineering]]
