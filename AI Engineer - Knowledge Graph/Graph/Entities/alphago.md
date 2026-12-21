---
type: kg-entity
kg_id: alphago
entity_kind: system
aliases: ["AlphaGo"]
tags: ["kg/system", "topic/rl-case-studies"]
---
# AlphaGo

Combines learned policy and value functions with rollout estimates and Monte Carlo tree search for Go.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero|AlphaGo Zero]] · reported · distinction = The Zero variant learns from a shared two-head network and search-guided self-play without human examples. Its simulations stop at leaves, whose estimates replace full rollouts. The earlier pipeline trains separate models before MCTS live play. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-841c17375701|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has value** 5–0 against Fan Hui; 4–1 against Lee Sedol with a similar version · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-90205038e714|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/go-board-environment|Go board decision task]] · reported · rules = 19×19 grid, area objective, capture when the opposing group has no empty adjacent liberties. Figure 16.5 shows two outcomes depending on who plays at X. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-840cf60b5985|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-apv-mcts|AlphaGo policy and value MCTS]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-7b1d33d8f7cb|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-training-pipeline|AlphaGo network training pipeline]] · reported · dataflow = Human positions train rollout and supervised policy networks. Policy gradient and self-play improve the policy; game positions and outcomes fit the value network by Monte Carlo evaluation. Supervised accuracy was 57% versus 44.4% cited prior work. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-5178c6699cd1|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · reported · scope = Evaluate the reinforcement-learned policy using outcomes and sparsely sampled positions from self-play. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3c22f8233504|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-learning|Supervised learning]] · reported · scope = Use human moves for supervised policy training. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-acb97aa00d04|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/silver-alphago-2016|Silver et al. 2016 AlphaGo]] **contains** this entity · reported · publication = Nature 529(7587), pages 484–489 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-references#^a-917e2d415757|Sutton and Barto · References (PDF 503–540)]]
