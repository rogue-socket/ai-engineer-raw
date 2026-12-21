---
type: kg-entity
kg_id: pocock-wayfinder-collapse
entity_kind: step
aliases: ["Collapse linked decisions into spec handoff"]
tags: ["kg/step", "topic/orchestration", "topic/software-design"]
---
# Collapse linked decisions into spec handoff

Once the map is solved, pass the resolved material to to-spec.

## Outgoing

- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-specification-handoff|Wayfinder specification handoff]] · description · routing = Hand off to to-spec; do not execute raw decision tickets as delivery work. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-add208b55a7b|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-3785510f6587|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-resolve|Resolve ticket in required mode]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = Linked decisions settle the map and the work can move into specification. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-efbb6a4783c4|Skills for Real Engineers: A Bottom-Up Analysis]]
