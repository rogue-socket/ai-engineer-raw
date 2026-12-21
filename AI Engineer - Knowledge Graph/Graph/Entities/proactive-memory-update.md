---
type: kg-entity
kg_id: proactive-memory-update
entity_kind: step
aliases: ["Update from corrections"]
tags: ["kg/step", "topic/agent-memory"]
---
# Update from corrections

Use edits or rejection as signals to refine memory.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-observe|Observe results after action]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-ef7a31fbb9b1|Proactive Agent Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-8503ce2fa5a1|Proactive Agent Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-seed|Seed memory from precedent]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]] · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-97c0390f7a2d|Proactive Agent Engineering]]
