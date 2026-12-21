---
type: kg-entity
kg_id: horthy-start-work
entity_kind: step
aliases: ["Start work from a signal"]
tags: ["kg/step", "topic/software-factories"]
---
# Start work from a signal

Launch an agent task when a feature request or incident arrives.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-forward-pressure|Factory forward pressure]] · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-be9ceec06b7a|12 Rules for a Software Factory That Doesn't Ship Slop]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-6b7ec4930353|12 Rules for a Software Factory That Doesn't Ship Slop]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/feature-request|Feature request]] **triggers** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-009275d62f5d|12 Rules for a Software Factory That Doesn't Ship Slop]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-ad543ed37820|12 Rules for a Software Factory That Doesn't Ship Slop]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/production-incident|Production incident]] **triggers** this entity · illustration · example = An incident page comes with a candidate PR and stack trace. · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-648e57bfed87|12 Rules for a Software Factory That Doesn't Ship Slop]]
