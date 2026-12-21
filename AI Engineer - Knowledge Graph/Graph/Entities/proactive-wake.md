---
type: kg-entity
kg_id: proactive-wake
entity_kind: step
aliases: ["Wake on trigger"]
tags: ["kg/step", "topic/agent-memory"]
---
# Wake on trigger

Start a run from an external event, operator schedule or agent-scheduled follow-up.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-trigger|Agent trigger]] · description · origins = External event, developer schedule, or a follow-up the agent schedules. · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-9f7d816d1255|Proactive Agent Engineering]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-decide|Decide whether to act or interrupt]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-84af493f5d9c|Proactive Agent Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/runkle-proactive-agents-2026#^a-a39e9ca9d6f4|Proactive Agent Engineering]]
