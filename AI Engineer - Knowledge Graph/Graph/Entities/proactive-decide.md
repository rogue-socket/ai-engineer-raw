---
type: kg-entity
kg_id: proactive-decide
entity_kind: step
aliases: ["Decide whether to act or interrupt"]
tags: ["kg/step", "topic/agent-memory"]
---
# Decide whether to act or interrupt

Evaluate the contribution using context and choose action, review or silence.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-act|Act within the earned permissions]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = Useful contribution and already authorized. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-b831ec2e7b5e|Proactive Agent Engineering]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-review|Request human review near the evidence]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = Action is useful and needs human judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-29a214d4f690|Proactive Agent Engineering]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-stay-silent|Finish without interruption]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = No useful interruption is justified. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-6cc2d523f709|Proactive Agent Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-c36ca800969c|Proactive Agent Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-wake|Wake on trigger]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-84af493f5d9c|Proactive Agent Engineering]]
