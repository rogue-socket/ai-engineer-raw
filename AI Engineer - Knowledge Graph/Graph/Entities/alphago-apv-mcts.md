---
type: kg-entity
kg_id: alphago-apv-mcts
entity_kind: method
aliases: ["AlphaGo policy and value MCTS"]
tags: ["kg/method", "topic/rl-case-studies"]
---
# AlphaGo policy and value MCTS

Guides search expansion with learned policy priors and blends rollout and value-network estimates of leaf state value.

## Outgoing

- **has value** v(s)=(1−η)v_θ(s)+ηG · definition · equation = 16.4 · scope = G is the rollout return at the selected leaf. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d6119476b1d9|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · definition · expansion = Learned supervised priors · leaf evaluation = Mix Monte Carlo rollout return and value network output. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-43dfd88d9339|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] · reported · scope = A fast policy simulates beyond the leaf, and a separately learned value approximator also estimates it. At the root choose the most visited edge. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-43b42e9a81a6|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-leaf-evaluation-comparison|AlphaGo leaf evaluation comparison]] **evaluates** this entity · observation · result = Value only beat rollout only, and their half-and-half mixture played best. The supervised prior played better than the trained RL prior during expansion against human opponents in their reported comparison. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-2bbf7d09a0bc|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-7b1d33d8f7cb|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
