---
type: kg-entity
kg_id: gsd-state-write-contract
entity_kind: rule
aliases: ["GSD state write contract"]
tags: ["kg/rule", "topic/orchestration"]
---
# GSD state write contract

Use a typed baseline, derive from the authoritative body, apply per-field preservation, and report actual persisted changes.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-single-derivation-owner|One owner per state or validation derivation]] · description · history = ADR-3180 read ownership, ADR-3408 write-side counterpart, ADR-3473 invariant layer. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-c15bb1c57426|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-architecture-decisions|GSD architecture decision chain]] · description · requirement = Implementation divergence from the normative contract is a code defect. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-f84041d16b68|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-file|GSD STATE.md]] **has constraint** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-2226795fc942|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-03239f856f52|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] **enforces** this entity · description · coordination = Lock state updates. The orchestrator validates once per wave to avoid concurrent hook races. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ab4a14e74acb|GSD Core Architecture: A Bottom-Up Analysis]]
