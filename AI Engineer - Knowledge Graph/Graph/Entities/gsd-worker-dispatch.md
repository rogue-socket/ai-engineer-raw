---
type: kg-entity
kg_id: gsd-worker-dispatch
entity_kind: step
aliases: ["Dispatch worker with scoped payload"]
tags: ["kg/step", "topic/orchestration"]
---
# Dispatch worker with scoped payload

Start the selected role with permissions, model and artifact context.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-collect|Collect and reconcile worker output]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-6d7c8dff14bf|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-agent-role-taxonomy|GSD worker role taxonomy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ee414bed0a64|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-9f347dd0dc03|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-model|Resolve role and model]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-20c12a5b3ae1|GSD Core Architecture: A Bottom-Up Analysis]]
