---
type: kg-entity
kg_id: shared-resource-serialization
entity_kind: method
aliases: ["Shared resource serialization"]
tags: ["kg/method", "topic/infrastructure"]
---
# Shared resource serialization

Serialize access where concurrent work must update a shared state.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-93498515e7bb|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-2842ed8a2b45|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-isolate-before-serialize|Isolate before serializing]] **applies** this entity · definition · scope = When a shared write is a real invariant and separate state cannot satisfy it. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-5e5be72a5c8b|Pstack Architecture: A Bottom-Up Analysis]]
