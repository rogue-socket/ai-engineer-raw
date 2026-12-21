---
type: kg-entity
kg_id: sdlc-eval-cluster
entity_kind: step
aliases: ["Cluster agent failures"]
tags: ["kg/step", "topic/evaluation"]
---
# Cluster agent failures

Group observed failures by common cause or symptom.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-repair|Revise the prompt or tool]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-c6c00d0901e6|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-8d123271ad49|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-run|Run benchmark]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-5b08eb7449ab|The New Software Lifecycle]]
