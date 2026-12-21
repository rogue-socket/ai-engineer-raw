---
type: kg-entity
kg_id: bandit-pick-arm
entity_kind: step
aliases: ["Select bandit arm"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/bandits"]
---
# Select bandit arm

Follow epsilon-greedy choice from the current estimates.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-9630f9747358|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-observe-arm-reward|Observe selected arm reward]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-d7f820de7ea3|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-583834fab19d|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-update-arm|Update selected arm estimate]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · condition = At the next bandit play. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-694508e12b2c|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
