---
type: kg-entity
kg_id: gsd-worker-collect
entity_kind: step
aliases: ["Collect and reconcile worker output"]
tags: ["kg/step", "topic/orchestration"]
---
# Collect and reconcile worker output

Read results or visible artifacts to determine what completed.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-host-artifact-reconciliation|GSD artifact-based worker completion]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-f7976a679ca0|GSD Core Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-persist|Persist updated workflow state]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-399d747a8558|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-389ba640a203|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-dispatch|Dispatch worker with scoped payload]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-6d7c8dff14bf|GSD Core Architecture: A Bottom-Up Analysis]]
