---
type: kg-entity
kg_id: gsd-worker-model
entity_kind: step
aliases: ["Resolve role and model"]
tags: ["kg/step", "topic/orchestration"]
---
# Resolve role and model

Choose a worker role and model tier according to profile and host.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · description · selection = opus, sonnet, haiku, or host inheritance by configured role profile. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ee9bb32a66a2|GSD Core Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-dispatch|Dispatch worker with scoped payload]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-20c12a5b3ae1|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ca2bcee1a6b3|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-load|Load worker context]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ee13b09d2974|GSD Core Architecture: A Bottom-Up Analysis]]
