---
type: kg-entity
kg_id: osmani-loop-escalate
entity_kind: step
aliases: ["Leave unresolved work for a person"]
tags: ["kg/step", "topic/orchestration"]
---
# Leave unresolved work for a person

Route items the loop cannot handle to the human triage inbox.

## Outgoing

- **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/review-escalation|Review escalation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-0fb923b253bf|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The loop cannot handle or resolve the finding. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-9dd478d41838|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-d4be1e4ebd22|Loop Engineering]]
