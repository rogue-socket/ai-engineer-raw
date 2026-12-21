---
type: kg-entity
kg_id: osmani-loop-draft
entity_kind: step
aliases: ["Draft repair in worktree"]
tags: ["kg/step", "topic/orchestration"]
---
# Draft repair in worktree

Delegate an isolated change to a worker agent.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-18be1b145bfc|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-isolate|Isolate selected repair]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-671acdfde734|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-56f4002f5ee8|Loop Engineering]]
