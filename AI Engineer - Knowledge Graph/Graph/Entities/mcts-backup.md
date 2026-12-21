---
type: kg-entity
kg_id: mcts-backup
entity_kind: step
aliases: ["Back up simulated return"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Back up simulated return

Update action estimates along the visited tree path.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-act|Select the real action at the root]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · condition = Decision-time budget or planning stopping rule is reached. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-03da8f87cc52|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** Use the simulated return to update the action-value averages on the traversed tree edges. · description · section = 8.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-22a1a081a8e6|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-select|Select descent through the current tree]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · condition = Budget remains; begin another iteration at the root. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-51ffa6304d48|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-748d56df9522|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-simulate|Simulate from selected state using a rollout policy]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-76413ddd1710|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-a9febafaa479|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
