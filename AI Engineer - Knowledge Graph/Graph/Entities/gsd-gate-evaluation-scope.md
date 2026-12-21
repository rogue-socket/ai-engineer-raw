---
type: kg-entity
kg_id: gsd-gate-evaluation-scope
entity_kind: implementation
aliases: ["GSD evaluation scope resolver"]
tags: ["kg/implementation", "topic/evaluation", "topic/verification"]
---
# GSD evaluation scope resolver

Single owner for identifying commits and files to evaluate, leaving policy to the consumer.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-single-derivation-owner|One owner per state or validation derivation]] · description · prior failure = Call sites chose incompatible commit/file intervals. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-4b64733e8abc|GSD Core Architecture: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-scope-resolution-report|GSD gate scope resolution report]] · description · scope = Reports degraded or unresolvable scope without blocking. Caller owns consequence. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-f0c77eece8fc|GSD Core Architecture: A Bottom-Up Analysis]]
