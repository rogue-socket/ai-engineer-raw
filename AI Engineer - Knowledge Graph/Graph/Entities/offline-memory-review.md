---
type: kg-entity
kg_id: offline-memory-review
entity_kind: step
aliases: ["Review recorded experience offline"]
tags: ["kg/step", "topic/agent-memory"]
---
# Review recorded experience offline

Reflect on transcripts and notes after the original sessions.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-memory-note|Agent memory note]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/martin-agent-coordination-memory-2026#^a-0f8c6d1cf84d|1,000 Claude Agents Formalized Fermat’s Last Theorem]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-session-transcript|Agent session transcript]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/martin-agent-coordination-memory-2026#^a-6e1c4c7780f7|1,000 Claude Agents Formalized Fermat’s Last Theorem]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/offline-memory-promote|Repair and promote memory]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/martin-agent-coordination-memory-2026#^a-2a121a9b2d6b|1,000 Claude Agents Formalized Fermat’s Last Theorem]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/in-session-note-step|Record useful memory during the session]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/martin-agent-coordination-memory-2026#^a-3d2aef954c7a|1,000 Claude Agents Formalized Fermat’s Last Theorem]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/martin-agent-coordination-memory-2026#^a-ff34ca2fb46f|1,000 Claude Agents Formalized Fermat’s Last Theorem]]
