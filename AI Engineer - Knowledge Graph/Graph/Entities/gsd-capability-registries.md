---
type: kg-entity
kg_id: gsd-capability-registries
entity_kind: implementation
aliases: ["GSD capability dispatch registries"]
tags: ["kg/implementation", "topic/orchestration"]
---
# GSD capability dispatch registries

Direct in-tree dispatch for first-party command families and restricted overlay path for installed capabilities.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-third-party-trust-boundary|GSD third-party capability trust boundary]] · description · source = ADR-1244; first-party directly resolved and external dispatch is project-scoped. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-1b5913b24fd7|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-routing-hub|GSD CommandRoutingHub]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-5ea00c9abafd|GSD Core Architecture: A Bottom-Up Analysis]]
