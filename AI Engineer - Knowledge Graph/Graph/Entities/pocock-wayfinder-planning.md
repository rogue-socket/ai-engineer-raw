---
type: kg-entity
kg_id: pocock-wayfinder-planning
entity_kind: process
aliases: ["Pocock Wayfinder planning workflow"]
tags: ["kg/process", "topic/orchestration", "topic/software-design"]
---
# Pocock Wayfinder planning workflow

Index work, open well-formed decisions, let workers claim the frontier, and hand resolved constraints to specification.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-claim|Claim one eligible frontier ticket]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-35ace52c1cb4|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-classify|Classify known decisions and unknowns]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-b1a6d278af72|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-collapse|Collapse linked decisions into spec handoff]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-3785510f6587|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-resolve|Resolve ticket in required mode]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-fd41306c6714|Skills for Real Engineers: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-tracker-adapters|Wayfinder tracker adapters]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-793ac3ed2345|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder|Pocock Wayfinder]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-f4e35c87ecb7|Skills for Real Engineers: A Bottom-Up Analysis]]
