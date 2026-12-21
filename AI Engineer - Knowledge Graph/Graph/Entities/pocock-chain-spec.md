---
type: kg-entity
kg_id: pocock-chain-spec
entity_kind: step
aliases: ["Write spec and blocked ticket graph"]
tags: ["kg/step", "topic/agent-skills"]
---
# Write spec and blocked ticket graph

Create behavioral specifications and tracer-bullet tasks with explicit dependencies.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-implement|Implement accepted tickets or spec graph]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-db77f1e086f7|Skills for Real Engineers: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-issue-dependency-graph|Pocock vertical-slice dependency graph]] · description · output = Behavioral spec and blocked vertical slices. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-f6d8804ee60a|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-grill|Align on domain and design]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · condition = Design is clear enough for specification. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-11e031aa2aa8|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-prototype|Prototype uncertain design and hand off]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-b2f7fdeeb544|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-eab3c470d1bf|Skills for Real Engineers: A Bottom-Up Analysis]]
