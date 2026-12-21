---
type: kg-entity
kg_id: gsd-worker-persist
entity_kind: step
aliases: ["Persist updated workflow state"]
tags: ["kg/step", "topic/orchestration"]
---
# Persist updated workflow state

Record the resulting state and evidence.

## Outgoing

- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-file|GSD STATE.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-65b4b593e295|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-e3f5623b44b5|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-collect|Collect and reconcile worker output]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-399d747a8558|GSD Core Architecture: A Bottom-Up Analysis]]
