---
type: kg-entity
kg_id: token-prefix-continuity
entity_kind: rule
aliases: ["Token-prefix continuity"]
tags: ["kg/rule", "topic/post-training"]
---
# Token-prefix continuity

The next-turn input retains the relevant original sampled token sequence exactly.

## Outgoing

- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/sampled-token-ids|Sampled token IDs]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-9f24ca336c91|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/renderers|Renderers]] **enforces** this entity · description · condition = Continuing the same interaction; material at tool-response or truncation boundaries. · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-52c8b9c1765e|Modern Post-Training]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-inspection|Rollout inspection]] **validates** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-48f6da20ccd6|Modern Post-Training]]
