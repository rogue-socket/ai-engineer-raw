---
type: kg-entity
kg_id: alphago-zero-learning-loop
entity_kind: process
aliases: ["AlphaGo Zero self-play training"]
tags: ["kg/process", "topic/rl-case-studies", "topic/post-training"]
---
# AlphaGo Zero self-play training

Iterates search-guided self-play, joint policy/value learning and periodic policy selection.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-generate|Generate self-play examples]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-eec79c2f062d|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-7e9ebeda26e7|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-select|Evaluate and select self-play policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d39cc6809c48|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-train|Train policy and value heads]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-915de5a0bac9|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-self-play|Self-play]] · reported · reported training runs = 4.9 million games for the smaller run, and 29 million games for the larger later evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-3d679943d100|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero|AlphaGo Zero]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-57aaec0fc7b8|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
