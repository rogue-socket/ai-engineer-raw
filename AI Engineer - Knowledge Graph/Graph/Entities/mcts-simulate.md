---
type: kg-entity
kg_id: mcts-simulate
entity_kind: step
aliases: ["Simulate from selected state using a rollout policy"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Simulate from selected state using a rollout policy

Sample subsequent decisions to generate a return.

## Outgoing

- **has value** Simulate the remainder from the selected frontier using the rollout policy. · description · section = 8.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-1d3cdbf0687a|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-76413ddd1710|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-expand|Expand selected leaf when allowed]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-58d2e0857efb|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-490968b25cd5|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
