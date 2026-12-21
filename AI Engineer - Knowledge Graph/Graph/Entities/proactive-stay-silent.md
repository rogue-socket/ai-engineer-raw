---
type: kg-entity
kg_id: proactive-stay-silent
entity_kind: step
aliases: ["Finish without interruption"]
tags: ["kg/step", "topic/agent-memory"]
---
# Finish without interruption

Do not notify when interruption would not add value.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-110cfe58ff65|Proactive Agent Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] **branches to** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = No useful interruption is justified. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-6cc2d523f709|Proactive Agent Engineering]]
