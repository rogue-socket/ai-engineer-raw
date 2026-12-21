---
type: kg-entity
kg_id: alphago-zero
entity_kind: system
aliases: ["AlphaGo Zero"]
tags: ["kg/system", "topic/rl-case-studies"]
---
# AlphaGo Zero

Learns Go by self-play with network-guided MCTS and a shared policy and value network.

## Outgoing

- **has value** 89 wins in 100 games · reported · opponent = AlphaGo Master · scope = Larger-network AlphaGo Zero after more training. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-570b67b46642|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-57aaec0fc7b8|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **compares** this entity · reported · distinction = The Zero variant learns from a shared two-head network and search-guided self-play without human examples. Its simulations stop at leaves, whose estimates replace full rollouts. The earlier pipeline trains separate models before MCTS live play. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-841c17375701|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/silver-alphago-zero-2017|Silver et al. 2017 AlphaGo Zero]] **contains** this entity · reported · publication = Nature 550(7676), pages 354–359 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-references#^a-55b662db834b|Sutton and Barto · References (PDF 503–540)]]
