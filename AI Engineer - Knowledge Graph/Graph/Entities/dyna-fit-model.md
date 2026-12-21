---
type: kg-entity
kg_id: dyna-fit-model
entity_kind: step
aliases: ["Update the transition model"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Update the transition model

Retain observed successor and reward for that state–action pair in the deterministic example.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-learning|Model learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-3c375371a830|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-15c418479af1|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-02dcfbe8e386|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-34601956eff5|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
