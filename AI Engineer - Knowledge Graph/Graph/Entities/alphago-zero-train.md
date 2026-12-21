---
type: kg-entity
kg_id: alphago-zero-train
entity_kind: step
aliases: ["Train policy and value heads"]
tags: ["kg/step", "topic/rl-case-studies"]
---
# Train policy and value heads

Use sampled history to fit the policy head to search and the value head to outcomes.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-select|Evaluate and select self-play policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = At a 1,000-training-step checkpoint in the cited configuration. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-33caf324a524|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-generate|Generate self-play examples]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-daebc7896940|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-915de5a0bac9|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
