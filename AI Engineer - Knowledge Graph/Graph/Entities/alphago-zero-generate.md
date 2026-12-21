---
type: kg-entity
kg_id: alphago-zero-generate
entity_kind: step
aliases: ["Generate self-play examples"]
tags: ["kg/step", "topic/rl-case-studies"]
---
# Generate self-play examples

Sample moves from tree-search probabilities and record the eventual outcome.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-train|Train policy and value heads]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-daebc7896940|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = Continue the game until terminal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-e2760ff59a34|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-eec79c2f062d|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-71aea1094a39|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
