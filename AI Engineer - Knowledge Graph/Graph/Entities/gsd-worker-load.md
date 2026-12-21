---
type: kg-entity
kg_id: gsd-worker-load
entity_kind: step
aliases: ["Load worker context"]
tags: ["kg/step", "topic/context-engineering"]
---
# Load worker context

Use shared CLI to load project and phase context.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-tools-cli|GSD tools CLI]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-dfe4aea4466e|GSD Core Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-model|Resolve role and model]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ee13b09d2974|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-3615b1e6c714|GSD Core Architecture: A Bottom-Up Analysis]]
