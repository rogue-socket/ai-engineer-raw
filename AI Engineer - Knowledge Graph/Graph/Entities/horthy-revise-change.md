---
type: kg-entity
kg_id: horthy-revise-change
entity_kind: step
aliases: ["Revise candidate from feedback"]
tags: ["kg/step", "topic/software-factories"]
---
# Revise candidate from feedback

Use a verification failure to guide another implementation attempt.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · condition = A revised candidate is available for verification. · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-1d977c150ca4|12 Rules for a Software Factory That Doesn't Ship Slop]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · condition = Feedback flags a candidate issue the agent can address. · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-6c23af2de3cd|12 Rules for a Software Factory That Doesn't Ship Slop]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-66481aa8144a|12 Rules for a Software Factory That Doesn't Ship Slop]]
