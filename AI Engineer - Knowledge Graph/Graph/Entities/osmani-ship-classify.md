---
type: kg-entity
kg_id: osmani-ship-classify
entity_kind: step
aliases: ["Classify shipping change"]
tags: ["kg/step", "topic/agent-skills"]
---
# Classify shipping change

Determine files, diff size and sensitive areas before review.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-fanout|Fan out independent reviews]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · condition = At least one streamlined condition fails, so fan out review. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-5a680d3d6326|Agent Skills Architecture: A Bottom-Up Analysis]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-streamlined|Use streamlined review]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · condition = At most two files and under 50 diff lines, with no auth, payments, data-access or config changes. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-03f638753732|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-af3a11a81844|Agent Skills Architecture: A Bottom-Up Analysis]]
