---
type: kg-entity
kg_id: pstack-isolate-before-serialize
entity_kind: rule
aliases: ["Isolate before serializing"]
tags: ["kg/rule", "topic/agent-skills"]
---
# Isolate before serializing

Separate writable state where possible and lock genuinely shared writes.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-resource-serialization|Shared resource serialization]] · definition · scope = When a shared write is a real invariant and separate state cannot satisfy it. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-5e5be72a5c8b|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** this entity · definition · family = architecture · scope = Separate writable state where possible and lock genuinely shared writes. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-80a39a6e6a41|Pstack Architecture: A Bottom-Up Analysis]]
