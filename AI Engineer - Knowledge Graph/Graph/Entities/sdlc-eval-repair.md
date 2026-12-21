---
type: kg-entity
kg_id: sdlc-eval-repair
entity_kind: step
aliases: ["Revise the prompt or tool"]
tags: ["kg/step", "topic/evaluation", "topic/context-engineering"]
---
# Revise the prompt or tool

Modify the harness element associated with the clustered issue.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-regression|Check evaluation regressions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-d0b13681d63c|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-cluster|Cluster agent failures]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-c6c00d0901e6|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-fa752dbc9bf2|The New Software Lifecycle]]
