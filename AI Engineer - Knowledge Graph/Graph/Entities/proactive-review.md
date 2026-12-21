---
type: kg-entity
kg_id: proactive-review
entity_kind: step
aliases: ["Request human review near the evidence"]
tags: ["kg/step", "topic/human-judgment"]
---
# Request human review near the evidence

Present decision, evidence and ownership handoff in the user's working interface.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-b6c1572f598c|Proactive Agent Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] **branches to** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · condition = Action is useful and needs human judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-29a214d4f690|Proactive Agent Engineering]]
