---
type: kg-entity
kg_id: async-collect-rollouts
entity_kind: step
aliases: ["Collect completed rollouts"]
tags: ["kg/step", "topic/post-training"]
---
# Collect completed rollouts

Orchestrator collects finished attempts into training batches.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-orchestration|Rollout orchestration]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-db52af9f9680|Modern Post-Training]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/async-update-weights|Update weights from available batches]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] · condition = For an individual training batch; other generation can run concurrently. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-4c7eec7fc0af|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-004e1f86bd0d|Modern Post-Training]]
