---
type: kg-entity
kg_id: gsd-state-preserve
entity_kind: step
aliases: ["Apply policy per state field"]
tags: ["kg/step", "topic/orchestration"]
---
# Apply policy per state field

Compare previous values and derived candidates according to each field's policy.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-field-preservation|GSD field preservation policies]] · description · previous policy = clear was removed, no policy row or executor. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-487dee3055e7|GSD Core Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-persist|Persist state under serialization]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-880c3a0d7b4e|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-derive|Derive metadata from state body]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-7b2ac718edf3|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-9f2c8e127d73|GSD Core Architecture: A Bottom-Up Analysis]]
