---
type: kg-entity
kg_id: verifiers-interception-server
entity_kind: implementation
aliases: ["Verifiers interception server"]
tags: ["kg/implementation", "topic/verification"]
---
# Verifiers interception server

A managed endpoint routing harness API requests into evaluation or training clients.

## Outgoing

- **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/evaluation-client|Evaluation client]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-d443957362b7|Modern Post-Training]]
- **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/training-client|Training client]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-a64f3def5d20|Modern Post-Training]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-api-adapter|Model API adapter]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-e08896684458|Modern Post-Training]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/brown-modern-post-training-2026#^a-c0e94e1d115e|Modern Post-Training]]
