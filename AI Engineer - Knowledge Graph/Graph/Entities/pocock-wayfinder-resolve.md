---
type: kg-entity
kg_id: pocock-wayfinder-resolve
entity_kind: step
aliases: ["Resolve ticket in required mode"]
tags: ["kg/step", "topic/orchestration", "topic/software-design"]
---
# Resolve ticket in required mode

Use a human decision or agent research as the type requires, then record the conclusion.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-collapse|Collapse linked decisions into spec handoff]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = Linked decisions settle the map and the work can move into specification. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-efbb6a4783c4|Skills for Real Engineers: A Bottom-Up Analysis]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-classify|Classify known decisions and unknowns]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = More work remains. Resolve one ticket this session except for research. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-59686505c99d|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-claim|Claim one eligible frontier ticket]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-bd830e3122c6|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-fd41306c6714|Skills for Real Engineers: A Bottom-Up Analysis]]
