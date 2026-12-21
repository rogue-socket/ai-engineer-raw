---
type: kg-entity
kg_id: bandit-observe-arm-reward
entity_kind: step
aliases: ["Observe selected arm reward"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/bandits"]
---
# Observe selected arm reward

Execute the selected action and record the resulting scalar reward.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-update-arm|Update selected arm estimate]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-9e206a787bd8|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-24ce529b1bf0|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-4ec1333543ab|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-pick-arm|Select bandit arm]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-d7f820de7ea3|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
