---
type: kg-entity
kg_id: gsd-conditional-workflow-read
entity_kind: method
aliases: ["GSD conditional workflow resource loading"]
tags: ["kg/method", "topic/orchestration"]
---
# GSD conditional workflow resource loading

Load a mode, template, or reference only when execution requires it.

## Outgoing

- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-eager-import-leak|Conditional eager-import context leak]] · description · exception = Always-MVP phase can eagerly import resources it always needs. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-95d682e4a980|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-workflow-byte-ratchet|GSD workflow byte-budget ratchet]] **uses** this entity · description · example = Discuss phase keeps dispatcher, nine modes, and templates separate. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-0c0dfd9aa7c5|GSD Core Architecture: A Bottom-Up Analysis]]
