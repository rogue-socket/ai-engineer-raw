---
type: kg-entity
kg_id: goal-attempt
entity_kind: step
aliases: ["Attempt work toward goal"]
tags: ["kg/step", "topic/orchestration"]
---
# Attempt work toward goal

Perform another iteration toward stated objective under its constraints.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-5e7041489f12|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-ad9f7eaaeb79|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · condition = Goal remains unmet within the turn budget. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-667d956aba6f|Practical Loop Engineering]]
