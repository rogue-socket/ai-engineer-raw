---
type: kg-entity
kg_id: osmani-loop-publish
entity_kind: step
aliases: ["Open PR and update issue"]
tags: ["kg/step", "topic/orchestration"]
---
# Open PR and update issue

Use the available connector to record verified change and issue state.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-connector|Agent tool connector]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-adbdc36ae587|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The draft meets the specification and check. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-0ddaad8fdcf6|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-91b7bae6517c|Loop Engineering]]
