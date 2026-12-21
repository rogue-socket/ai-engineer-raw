---
type: kg-entity
kg_id: gsd-adaptive-context-enrichment
entity_kind: rule
aliases: ["GSD adaptive context enrichment"]
tags: ["kg/rule", "topic/context-engineering"]
---
# GSD adaptive context enrichment

Add broader project evidence when configured context window is large enough.

## Outgoing

- **has value** 500000 tokens · reported · metric = minimum configured context window for enrichment · scope = Threshold cited in the analyzed version. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-d44760884602|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-context-file|GSD CONTEXT.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-c3282b34d39e|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-requirements-file|GSD REQUIREMENTS.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-556e07002e2a|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-research-file|GSD RESEARCH.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-124d919a6e45|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] **applies** this entity · description · large context additions = ['prior summaries', 'phase research and context', 'broader requirements for verifiers'] · below threshold = Truncated, cache-friendly context. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-643be0588d35|GSD Core Architecture: A Bottom-Up Analysis]]
