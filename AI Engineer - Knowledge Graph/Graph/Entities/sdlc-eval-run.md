---
type: kg-entity
kg_id: sdlc-eval-run
entity_kind: step
aliases: ["Run benchmark"]
tags: ["kg/step", "topic/evaluation"]
---
# Run benchmark

Measure agent behavior against repeated test cases.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-cluster|Cluster agent failures]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-5b08eb7449ab|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-2327268a8080|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-monitor|Monitor live behavior]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · condition = Production produces a new failure case. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-d2f1ac1469f3|The New Software Lifecycle]]
