---
type: kg-entity
kg_id: async-rl-loop
entity_kind: process
aliases: ["Asynchronous RL rollout loop"]
tags: ["kg/process", "topic/reinforcement-learning"]
---
# Asynchronous RL rollout loop

Overlap inference that gathers attempts with updates computed from previously completed attempts.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/weight-version|Model weight version]] · description · tradeoff = Some attempts were generated with earlier weights; accepting them reduces waiting on slow attempts. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-fb55be915963|Modern Post-Training]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/async-collect-rollouts|Collect completed rollouts]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-004e1f86bd0d|Modern Post-Training]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/async-generate-rollout|Generate rollout asynchronously]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-e1980a62dc3b|Modern Post-Training]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/async-update-weights|Update weights from available batches]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-fcde29a8ba70|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/prime-rl|Prime RL]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-c235aabc7d62|Modern Post-Training]]
