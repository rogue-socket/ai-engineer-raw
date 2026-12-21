---
type: kg-entity
kg_id: scheduled-find-report
entity_kind: step
aliases: ["Find matching issue or report"]
tags: ["kg/step", "topic/orchestration"]
---
# Find matching issue or report

Poll on a schedule for work matching the routing rules.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-automation|Scheduled agent automation]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-e91655b1b9a8|Practical Loop Engineering]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-complete-goal|Complete bounded follow-up]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] · condition = The scan finds a matching issue or report. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-7ab65af2c65f|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-c284e8d5d0b1|Practical Loop Engineering]]
