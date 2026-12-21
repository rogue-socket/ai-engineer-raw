---
type: kg-entity
kg_id: sdlc-eval-regression
entity_kind: step
aliases: ["Check evaluation regressions"]
tags: ["kg/step", "topic/evaluation", "topic/verification"]
---
# Check evaluation regressions

Test the revision against the regression suite.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-monitor|Monitor live behavior]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-70dfa0c529fd|The New Software Lifecycle]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-6ff53f8071d1|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-repair|Revise the prompt or tool]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-eval-improvement-loop|Agent evaluation improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-d0b13681d63c|The New Software Lifecycle]]
