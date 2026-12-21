---
type: kg-entity
kg_id: mcts-expand
entity_kind: step
aliases: ["Expand selected leaf when allowed"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Expand selected leaf when allowed

Add a node or available successor to the explicit search tree.

## Outgoing

- **has value** Optionally add a successor node and its action edge. · description · section = 8.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-5f0981c82d27|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-simulate|Simulate from selected state using a rollout policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-58d2e0857efb|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-select|Select descent through the current tree]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-0e531478f040|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-e665f9707582|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
