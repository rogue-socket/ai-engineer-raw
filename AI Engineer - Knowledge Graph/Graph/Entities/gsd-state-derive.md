---
type: kg-entity
kg_id: gsd-state-derive
entity_kind: step
aliases: ["Derive metadata from state body"]
tags: ["kg/step", "topic/orchestration"]
---
# Derive metadata from state body

Construct candidate frontmatter from authoritative state text.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-file|GSD STATE.md]] · description · authoritative part = body · derived part = frontmatter · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-98a02ae96f1f|GSD Core Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-preserve|Apply policy per state field]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-7b2ac718edf3|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-open|Open typed state transaction]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-1b645ba38c0a|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-e659386b587e|GSD Core Architecture: A Bottom-Up Analysis]]
