---
type: kg-entity
kg_id: async-generate-rollout
entity_kind: step
aliases: ["Generate rollout asynchronously"]
tags: ["kg/step", "topic/post-training"]
---
# Generate rollout asynchronously

Inference workers produce attempts as trainer updates proceed.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/inference-serving|Inference serving]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-7b26b167cdf5|Modern Post-Training]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/weight-version|Model weight version]] · recommendation · purpose = Quantify data age alongside throughput. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-6de34652e513|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/async-rl-loop|Asynchronous RL rollout loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-e1980a62dc3b|Modern Post-Training]]
