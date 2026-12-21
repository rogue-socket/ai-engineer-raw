---
type: kg-entity
kg_id: gsd-orchestrator-worker-cycle
entity_kind: process
aliases: ["GSD orchestrator–worker cycle"]
tags: ["kg/process", "topic/orchestration"]
---
# GSD orchestrator–worker cycle

Load a scoped bundle, resolve role and model, dispatch, collect output, and update state.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-thin-orchestrator|GSD thin orchestrator]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-1449598fe789|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-collect|Collect and reconcile worker output]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-389ba640a203|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-dispatch|Dispatch worker with scoped payload]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-9f347dd0dc03|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-load|Load worker context]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-3615b1e6c714|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-model|Resolve role and model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ca2bcee1a6b3|GSD Core Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-persist|Persist updated workflow state]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-e3f5623b44b5|GSD Core Architecture: A Bottom-Up Analysis]]
