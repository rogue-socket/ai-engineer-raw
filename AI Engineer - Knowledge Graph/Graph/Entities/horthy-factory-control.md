---
type: kg-entity
kg_id: horthy-factory-control
entity_kind: process
aliases: ["Horthy's factory feedback loop"]
tags: ["kg/process", "topic/software-factories"]
---
# Horthy's factory feedback loop

Workflow that starts candidate changes from product and operational events and checks them continuously.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-112a86bd1293|12 Rules for a Software Factory That Doesn't Ship Slop]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-revise-change|Revise candidate from feedback]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-66481aa8144a|12 Rules for a Software Factory That Doesn't Ship Slop]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-start-work|Start work from a signal]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-ad543ed37820|12 Rules for a Software Factory That Doesn't Ship Slop]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** this entity · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-40851f953cc7|12 Rules for a Software Factory That Doesn't Ship Slop]]
