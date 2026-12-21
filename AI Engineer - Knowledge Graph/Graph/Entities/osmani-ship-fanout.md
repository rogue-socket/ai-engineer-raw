---
type: kg-entity
kg_id: osmani-ship-fanout
entity_kind: step
aliases: ["Fan out independent reviews"]
tags: ["kg/step", "topic/agent-skills"]
---
# Fan out independent reviews

Launch code, testing and security reviewers together.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-code-reviewer|Osmani code-reviewer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-3e60d18208f3|Agent Skills Architecture: A Bottom-Up Analysis]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-security-auditor|Osmani security-auditor]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-24d934ffabdc|Agent Skills Architecture: A Bottom-Up Analysis]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-test-engineer|Osmani test-engineer]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-85a3e2d10fa2|Agent Skills Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-consolidate|Consolidate readiness and rollback]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-d556e56c0411|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-classify|Classify shipping change]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · condition = At least one streamlined condition fails, so fan out review. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-5a680d3d6326|Agent Skills Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-dc6845f3c50c|Agent Skills Architecture: A Bottom-Up Analysis]]
