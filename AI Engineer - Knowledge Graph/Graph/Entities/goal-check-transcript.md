---
type: kg-entity
kg_id: goal-check-transcript
entity_kind: step
aliases: ["Evaluate stated completion"]
tags: ["kg/step", "topic/evaluation"]
---
# Evaluate stated completion

Check the transcript against the explicit rules before allowing the task to stop.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-finish|Finish goal run]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · condition = Success checks pass or the turn limit has been reached. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-6ba9182fdb22|Practical Loop Engineering]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-goal-evaluator|Claude Code goal evaluator]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-78064b8548c2|Practical Loop Engineering]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-attempt|Attempt work toward goal]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · condition = Goal remains unmet within the turn budget. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-667d956aba6f|Practical Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-attempt|Attempt work toward goal]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-5e7041489f12|Practical Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-246121522d60|Practical Loop Engineering]]
