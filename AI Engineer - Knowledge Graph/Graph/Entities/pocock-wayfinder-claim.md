---
type: kg-entity
kg_id: pocock-wayfinder-claim
entity_kind: step
aliases: ["Claim one eligible frontier ticket"]
tags: ["kg/step", "topic/orchestration", "topic/software-design"]
---
# Claim one eligible frontier ticket

Assign before work to coordinate with other sessions.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-resolve|Resolve ticket in required mode]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-bd830e3122c6|Skills for Real Engineers: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-decision-frontier|Pocock decision frontier]] · description · claim = Assign once before work and choose only unclaimed, unblocked, open tickets. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-ead7b47adcf5|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-classify|Classify known decisions and unknowns]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = An open, unblocked, unclaimed ticket is available. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-6c59cbbdab83|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-35ace52c1cb4|Skills for Real Engineers: A Bottom-Up Analysis]]
