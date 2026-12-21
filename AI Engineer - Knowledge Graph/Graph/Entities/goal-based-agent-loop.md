---
type: kg-entity
kg_id: goal-based-agent-loop
entity_kind: process
aliases: ["Goal-based agent loop"]
tags: ["kg/process", "topic/orchestration"]
---
# Goal-based agent loop

Repeat work until an evaluator confirms an explicit completion condition or a stopping budget is reached.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-attempt|Attempt work toward goal]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-ad9f7eaaeb79|Practical Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-246121522d60|Practical Loop Engineering]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-finish|Finish goal run]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-e74a2558b1d2|Practical Loop Engineering]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-ab07dc407391|Practical Loop Engineering]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · scope = A separate evaluator checks the stated stopping condition. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-089f5209e625|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-goal-command|Claude Code /goal]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-9310bcb6b29b|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-goal-command|Codex /goal]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-b0a035209445|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-complete-goal|Complete bounded follow-up]] **invokes** this entity · illustration · scope = Per-run success can mean local tests pass or all current reports are handled. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-3d8a0ca5f5a4|Practical Loop Engineering]]
