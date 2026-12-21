---
type: kg-entity
kg_id: gsd-phase-verify
entity_kind: step
aliases: ["Verify workflow output"]
tags: ["kg/step", "topic/verification"]
---
# Verify workflow output

Evaluate behavior and evidence against declared criteria.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-ship|Ship verified work]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · condition = Verification and release gates permit shipping. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-c520696aecee|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ed10751ec47e|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-dbd60530f197|GSD Core Architecture: A Bottom-Up Analysis]]
