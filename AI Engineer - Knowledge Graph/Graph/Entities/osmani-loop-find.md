---
type: kg-entity
kg_id: osmani-loop-find
entity_kind: step
aliases: ["Discover and retain candidate work"]
tags: ["kg/step", "topic/orchestration"]
---
# Discover and retain candidate work

Run the triage skill and record actionable findings in external state.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-isolate|Isolate selected repair]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The finding is actionable in the loop. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-49266ae18ef6|Loop Engineering]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-97bd5dbf5054|Loop Engineering]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-state-artifact|External loop state]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-09906e3ff55a|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-320e8617236e|Loop Engineering]]
