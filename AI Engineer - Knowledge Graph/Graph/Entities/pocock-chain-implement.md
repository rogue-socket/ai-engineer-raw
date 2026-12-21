---
type: kg-entity
kg_id: pocock-chain-implement
entity_kind: step
aliases: ["Implement accepted tickets or spec graph"]
tags: ["kg/step", "topic/agent-skills"]
---
# Implement accepted tickets or spec graph

Choose independent per-ticket implementation or execute the approved graph with parallel workers.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/test-driven-development|Test-driven development]] · description · parallelism = Spec graph can run independent workers on one integration branch. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-37f700ecba01|Skills for Real Engineers: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-review|Review standards and spec axes independently]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-6f3554878439|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-spec|Write spec and blocked ticket graph]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-db77f1e086f7|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-a8d1702bf109|Skills for Real Engineers: A Bottom-Up Analysis]]
