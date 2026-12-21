---
type: kg-entity
kg_id: bandit-update-arm
entity_kind: step
aliases: ["Update selected arm estimate"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/bandits"]
---
# Update selected arm estimate

Increment the count and take a sample averaging update for that arm.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-af0db3c5b7b8|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-pick-arm|Select bandit arm]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · condition = At the next bandit play. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-694508e12b2c|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-b9574085cefb|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-observe-arm-reward|Observe selected arm reward]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-9e206a787bd8|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
