---
type: kg-entity
kg_id: monte-carlo-tree-search
entity_kind: process
aliases: ["Monte Carlo tree search"]
tags: ["kg/process", "topic/value-estimation"]
---
# Monte Carlo tree search

Build an adaptive partial search tree with simulated trajectories, using estimates to direct future search.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · scope = At each real decision, collect complete or truncated simulated trajectories from the current root and use their returns to update the tree. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-eb1688ac3915|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-act|Select the real action at the root]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-6f45787e4128|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-a9febafaa479|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-expand|Expand selected leaf when allowed]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-e665f9707582|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-select|Select descent through the current tree]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-0ac976ddc173|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-simulate|Simulate from selected state using a rollout policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-490968b25cd5|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** The chapter links the method to computer Go, Monte Carlo control and heuristic search. Branching search control adapts to observed returns rather than extending all continuations to equal depth. · description · section = 8.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-fc0947c97381|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** The tree policy balances trying unexplored actions and extending actions with high estimated returns, for example via UCB. Below the frontier, choose actions using a cheaper rollout policy. The tree is rooted at the current state and can retain useful estimates for the next decision. · description · figure = 8.10 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-08847ccb9199|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-9ff95ddc2ce5|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-d890fa65aa7d|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-apv-mcts|AlphaGo policy and value MCTS]] **subtype of** this entity · definition · expansion = Learned supervised priors · leaf evaluation = Mix Monte Carlo rollout return and value network output. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-43dfd88d9339|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] **invokes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-9847b2b174fe|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
