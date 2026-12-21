---
type: kg-entity
kg_id: rl-experience-replay
entity_kind: method
aliases: ["Experience replay"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Experience replay

Stores observed transitions and reuses randomly sampled transitions for training updates.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **uses** this entity · reported · transition = (state, action, reward, successor state) · sampling = Uniform mini-batches of stored transitions break the immediate sequence of training updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-d6e94ad0041e|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
