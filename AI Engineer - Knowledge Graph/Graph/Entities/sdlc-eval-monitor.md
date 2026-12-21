---
type: kg-entity
kg_id: sdlc-eval-monitor
entity_kind: step
aliases: ["Monitor live behavior"]
tags: ["kg/step", "topic/evaluation"]
---
# Monitor live behavior

Watch production for new failure cases.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-run|Run benchmark]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · condition = Production produces a new failure case. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-d2f1ac1469f3|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-756cc8e767a6|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-regression|Check evaluation regressions]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-70dfa0c529fd|The New Software Lifecycle]]
