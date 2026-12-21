---
type: kg-entity
kg_id: goal-finish
entity_kind: step
aliases: ["Finish goal run"]
tags: ["kg/step", "topic/orchestration"]
---
# Finish goal run

Stop success or stop on the attempt limit.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-e74a2558b1d2|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · condition = Success checks pass or the turn limit has been reached. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-6ba9182fdb22|Practical Loop Engineering]]
