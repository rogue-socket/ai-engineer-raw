---
type: kg-entity
kg_id: proactive-act
entity_kind: step
aliases: ["Act within the earned permissions"]
tags: ["kg/step", "topic/agent-safety"]
---
# Act within the earned permissions

Execute a bounded useful action when evidence and permissions allow.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-autonomy-expansion|Earned autonomy expansion]] · illustration · example = Move from suggested times to booking when corrections consistently drop. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-04940376f0e3|Proactive Agent Engineering]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/runtime-rule|Runtime rule]] · recommendation · scope = Execution layer checks access and approvals independent of stored preferences. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-ac0ad5a97e72|Proactive Agent Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-f7a2d928f874|Proactive Agent Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] **branches to** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = Useful contribution and already authorized. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-b831ec2e7b5e|Proactive Agent Engineering]]
