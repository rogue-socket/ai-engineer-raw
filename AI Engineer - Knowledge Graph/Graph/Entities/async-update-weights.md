---
type: kg-entity
kg_id: async-update-weights
entity_kind: step
aliases: ["Update weights from available batches"]
tags: ["kg/step", "topic/post-training"]
---
# Update weights from available batches

The trainer updates model parameters from assembled batches.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/model-weight-update|Model-weight update]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-b94af3680626|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/async-collect-rollouts|Collect completed rollouts]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] · condition = For an individual training batch; other generation can run concurrently. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-4c7eec7fc0af|Modern Post-Training]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-fcde29a8ba70|Modern Post-Training]]
