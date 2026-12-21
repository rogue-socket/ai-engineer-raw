---
type: kg-entity
kg_id: dyna-direct-update
entity_kind: step
aliases: ["Update values from real experience"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Update values from real experience

Apply the one-step Q-learning update to the real sample.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-2ad71be5d35c|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-direct-learning|Direct reinforcement learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-0445edf91550|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-fit-model|Update the transition model]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-02dcfbe8e386|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-22c7dc7a6bb5|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-real-step|Take action and observe a real transition]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-eaf5841e7520|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
