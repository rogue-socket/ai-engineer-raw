---
type: kg-entity
kg_id: mcts-select
entity_kind: step
aliases: ["Select descent through the current tree"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Select descent through the current tree

Apply a tree policy balancing exploration and exploitation to reach a leaf.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-e62aaf073d40|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** Follow the tree policy from the root to a leaf. · description · section = 8.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-7f0e0aa4ee1e|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-expand|Expand selected leaf when allowed]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-0e531478f040|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · condition = Budget remains; begin another iteration at the root. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-51ffa6304d48|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-0ac976ddc173|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
