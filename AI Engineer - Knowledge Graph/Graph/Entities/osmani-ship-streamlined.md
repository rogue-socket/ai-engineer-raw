---
type: kg-entity
kg_id: osmani-ship-streamlined
entity_kind: step
aliases: ["Use streamlined review"]
tags: ["kg/step", "topic/agent-skills"]
---
# Use streamlined review

Skip specialist fan-out only when all small-change constraints are satisfied.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-consolidate|Consolidate readiness and rollback]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-8a9ea8684b2e|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-classify|Classify shipping change]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · condition = At most two files and under 50 diff lines, with no auth, payments, data-access or config changes. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-03f638753732|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-b39274224a90|Agent Skills Architecture: A Bottom-Up Analysis]]
