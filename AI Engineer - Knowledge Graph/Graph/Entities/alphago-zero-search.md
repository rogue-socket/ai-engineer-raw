---
type: kg-entity
kg_id: alphago-zero-search
entity_kind: step
aliases: ["Run network-guided tree search"]
tags: ["kg/step", "topic/rl-case-studies"]
---
# Run network-guided tree search

Compute a distribution over moves from MCTS using neural policy and value outputs.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-9847b2b174fe|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-generate|Generate self-play examples]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-71aea1094a39|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-generate|Generate self-play examples]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = Continue the game until terminal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-e2760ff59a34|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-7e9ebeda26e7|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-select|Evaluate and select self-play policy]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = Continue self-play with the accepted policy or previous incumbent. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-6e2cdd7c241e|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
