---
type: kg-entity
kg_id: scheduled-complete-goal
entity_kind: step
aliases: ["Complete bounded follow-up"]
tags: ["kg/step", "topic/orchestration"]
---
# Complete bounded follow-up

Use explicit criteria on a matching issue or feedback batch.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · illustration · scope = Per-run success can mean local tests pass or all current reports are handled. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-3d8a0ca5f5a4|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-find-report|Find matching issue or report]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] · condition = The scan finds a matching issue or report. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-7ab65af2c65f|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-d68bb93992a4|Practical Loop Engineering]]
