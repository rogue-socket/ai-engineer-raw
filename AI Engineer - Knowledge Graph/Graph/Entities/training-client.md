---
type: kg-entity
kg_id: training-client
entity_kind: implementation
aliases: ["Training client"]
tags: ["kg/implementation", "topic/post-training"]
---
# Training client

The interception client that retains token-level metadata for training.

## Outgoing

- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/sampled-token-ids|Sampled token IDs]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-d7802db2f577|Modern Post-Training]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/token-log-probability|Token log probability]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-609041e0c4df|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiers-interception-server|Verifiers interception server]] **exposes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-a64f3def5d20|Modern Post-Training]]
