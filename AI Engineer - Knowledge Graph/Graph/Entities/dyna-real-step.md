---
type: kg-entity
kg_id: dyna-real-step
entity_kind: step
aliases: ["Take action and observe a real transition"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Take action and observe a real transition

Use current policy in the real environment.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-eaf5841e7520|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · condition = After the allocated planning updates, return to acting in the environment. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-55f1f7b44f2e|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-7c08c0620759|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
