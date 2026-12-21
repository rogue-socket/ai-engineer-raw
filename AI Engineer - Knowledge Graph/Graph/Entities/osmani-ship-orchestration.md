---
type: kg-entity
kg_id: osmani-ship-orchestration
entity_kind: process
aliases: ["Osmani /ship orchestration"]
tags: ["kg/process", "topic/orchestration"]
---
# Osmani /ship orchestration

Classify change risk, run bounded independent review when needed, and produce a rollback-backed decision.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-persona-no-delegation|Osmani persona orchestration boundary]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-454549a05235|Agent Skills Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-classify|Classify shipping change]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-af3a11a81844|Agent Skills Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-consolidate|Consolidate readiness and rollback]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-5025321e1082|Agent Skills Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-fanout|Fan out independent reviews]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-dc6845f3c50c|Agent Skills Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-streamlined|Use streamlined review]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-b39274224a90|Agent Skills Architecture: A Bottom-Up Analysis]]
