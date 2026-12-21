---
type: kg-entity
kg_id: gsd-single-derivation-owner
entity_kind: rule
aliases: ["One owner per state or validation derivation"]
tags: ["kg/rule", "topic/verification"]
---
# One owner per state or validation derivation

Centralize decisions about scope and state so independent consumers cannot silently diverge.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-gate-evaluation-scope|GSD evaluation scope resolver]] **applies** this entity · description · prior failure = Call sites chose incompatible commit/file intervals. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-4b64733e8abc|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-contract|GSD state write contract]] **applies** this entity · description · history = ADR-3180 read ownership, ADR-3408 write-side counterpart, ADR-3473 invariant layer. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-c15bb1c57426|GSD Core Architecture: A Bottom-Up Analysis]]
