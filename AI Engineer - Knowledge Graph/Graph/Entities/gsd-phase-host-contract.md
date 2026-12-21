---
type: kg-entity
kg_id: gsd-phase-host-contract
entity_kind: artifact
aliases: ["GSD loop host declaration"]
tags: ["kg/artifact", "topic/orchestration"]
---
# GSD loop host declaration

Machine-readable phases declare extension points, role dispatch, and inputs and outputs.

## Outgoing

- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-capability-fragment|GSD capability fragment]] · description · example = Multiple independent capability fragments attach to plan-pre without modifying workflow spine. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-05abd8563a2c|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **uses** this entity · description · points = ['execute:pre', 'execute:wave:pre', 'execute:wave:post', 'execute:post'] · roles = ['executor', 'verifier', 'code-reviewer'] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-7f59895a8f54|GSD Core Architecture: A Bottom-Up Analysis]]
