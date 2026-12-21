---
type: kg-entity
kg_id: horthy-check-change
entity_kind: step
aliases: ["Check candidate change"]
tags: ["kg/step", "topic/software-factories"]
---
# Check candidate change

Run fast automated verification against the candidate change before human review.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-back-pressure|Verification back-pressure]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-53d6ac9d5865|12 Rules for a Software Factory That Doesn't Ship Slop]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-revise-change|Revise candidate from feedback]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · condition = Feedback flags a candidate issue the agent can address. · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-6c23af2de3cd|12 Rules for a Software Factory That Doesn't Ship Slop]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/formal-verification|Formal verification]] · description · scope = Illustrative formal or Lean checks, alongside CI, review, tests and lint. · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-9b9db8a21dae|12 Rules for a Software Factory That Doesn't Ship Slop]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-59e28411e078|12 Rules for a Software Factory That Doesn't Ship Slop]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-112a86bd1293|12 Rules for a Software Factory That Doesn't Ship Slop]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-revise-change|Revise candidate from feedback]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · condition = A revised candidate is available for verification. · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-1d977c150ca4|12 Rules for a Software Factory That Doesn't Ship Slop]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-start-work|Start work from a signal]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/horthy-factory-rules#^a-6b7ec4930353|12 Rules for a Software Factory That Doesn't Ship Slop]]
