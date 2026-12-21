---
type: kg-entity
kg_id: gsd-phase-plan
entity_kind: step
aliases: ["Plan units of work"]
tags: ["kg/step", "topic/orchestration"]
---
# Plan units of work

Prepare independent or dependent plan artifacts.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-c8c1f5dc23f1|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-package-legitimacy-gate|GSD Package Legitimacy Gate]] · description · policy = Unverified proposals removed. Suspect or assumed packages flagged and kept. Retain an audit table. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-8315b3686912|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-3cba712fe3b1|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-discuss|Discuss workflow context]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-dbc58c4bbab7|GSD Core Architecture: A Bottom-Up Analysis]]
