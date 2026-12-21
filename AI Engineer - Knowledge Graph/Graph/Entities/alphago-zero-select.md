---
type: kg-entity
kg_id: alphago-zero-select
entity_kind: step
aliases: ["Evaluate and select self-play policy"]
tags: ["kg/step", "topic/rl-case-studies", "topic/evaluation"]
---
# Evaluate and select self-play policy

At a checkpoint, compare a new network against the incumbent and adopt it if it meets the threshold.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = Continue self-play with the accepted policy or previous incumbent. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-6e2cdd7c241e|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d39cc6809c48|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-train|Train policy and value heads]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = At a 1,000-training-step checkpoint in the cited configuration. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-33caf324a524|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
