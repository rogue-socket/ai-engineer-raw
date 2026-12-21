---
type: kg-entity
kg_id: gsd-state-file
entity_kind: artifact
aliases: ["GSD STATE.md"]
tags: ["kg/artifact", "topic/orchestration"]
---
# GSD STATE.md

File-backed workflow state whose document body is authoritative over redundant frontmatter.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-contract|GSD state write contract]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-2226795fc942|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-initialize|Initialize project state]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-a9cf17c05852|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-derive|Derive metadata from state body]] **consumes** this entity · description · authoritative part = body · derived part = frontmatter · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-98a02ae96f1f|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-persist|Persist updated workflow state]] **modifies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-65b4b593e295|GSD Core Architecture: A Bottom-Up Analysis]]
