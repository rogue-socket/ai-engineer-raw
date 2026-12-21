---
type: kg-entity
kg_id: mcts-act
entity_kind: step
aliases: ["Select the real action at the root"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Select the real action at the root

Choose the root decision once planning time or budget is reached.

## Outgoing

- **has value** Repeat within the time budget and select an action at the root, often using the highest visit count. · description · section = 8.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-a31f832a9993|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · condition = Decision-time budget or planning stopping rule is reached. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-03da8f87cc52|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-6f45787e4128|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
