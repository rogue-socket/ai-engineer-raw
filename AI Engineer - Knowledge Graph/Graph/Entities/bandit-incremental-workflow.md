---
type: kg-entity
kg_id: bandit-incremental-workflow
entity_kind: process
aliases: ["Incremental epsilon-greedy bandit workflow"]
tags: ["kg/process", "topic/reinforcement-learning", "topic/bandits"]
---
# Incremental epsilon-greedy bandit workflow

Select an arm, observe reward, update its visit count and target estimate, and repeat.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-observe-arm-reward|Observe selected arm reward]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-4ec1333543ab|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-pick-arm|Select bandit arm]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-583834fab19d|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-update-arm|Update selected arm estimate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-b9574085cefb|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
