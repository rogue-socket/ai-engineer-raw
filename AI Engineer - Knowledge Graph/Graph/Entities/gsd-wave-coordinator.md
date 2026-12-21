---
type: kg-entity
kg_id: gsd-wave-coordinator
entity_kind: implementation
aliases: ["GSD dependency-wave coordinator"]
tags: ["kg/implementation", "topic/orchestration"]
---
# GSD dependency-wave coordinator

Fan out independent plans, serialize dependent plans and reconcile shared state.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-adaptive-context-enrichment|GSD adaptive context enrichment]] · description · large context additions = ['prior summaries', 'phase research and context', 'broader requirements for verifiers'] · below threshold = Truncated, cache-friendly context. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-643be0588d35|GSD Core Architecture: A Bottom-Up Analysis]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-resource-serialization|Shared resource serialization]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-93498515e7bb|GSD Core Architecture: A Bottom-Up Analysis]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-fresh-agent-context|GSD fresh context per worker]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-e86fd409dd3f|GSD Core Architecture: A Bottom-Up Analysis]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-contract|GSD state write contract]] · description · coordination = Lock state updates. The orchestrator validates once per wave to avoid concurrent hook races. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ab4a14e74acb|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-b42429fc94a1|GSD Core Architecture: A Bottom-Up Analysis]]
