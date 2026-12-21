---
type: kg-entity
kg_id: pocock-wayfinder-classify
entity_kind: step
aliases: ["Classify known decisions and unknowns"]
tags: ["kg/step", "topic/orchestration", "topic/software-design"]
---
# Classify known decisions and unknowns

Open a ticket for sharp questions, leave ambiguous questions in fog, and exclude rejected work.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-claim|Claim one eligible frontier ticket]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = An open, unblocked, unclaimed ticket is available. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-6c59cbbdab83|Skills for Real Engineers: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-fog|Wayfinder fog of war]] · description · criterion = Open issue when the question can be phrased sharply even if blocked. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-4e2777684368|Skills for Real Engineers: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-out-of-scope|Wayfinder excluded work]] · description · scope = Explicit exclusion is closed and does not resume in the same map. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-182707111ae6|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-b1a6d278af72|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-resolve|Resolve ticket in required mode]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = More work remains. Resolve one ticket this session except for research. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-59686505c99d|Skills for Real Engineers: A Bottom-Up Analysis]]
