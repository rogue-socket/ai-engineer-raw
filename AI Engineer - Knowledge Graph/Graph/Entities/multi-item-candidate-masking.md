---
type: kg-entity
kg_id: multi-item-candidate-masking
entity_kind: method
aliases: ["Multi-item candidate masking"]
tags: ["kg/method", "topic/search-recommendations"]
---
# Multi-item candidate masking

Score more than one fixed candidate in one request by restricting the candidate space.

## Outgoing

- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/candidate-log-probability-scoring|Candidate log-probability scoring]] · definition · request behavior = One request for multiple candidates. · compute scaling = Work remains linear in candidate count. · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-974662490ffc|Advancing Generative Recommendation Inference]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sglang|SGLang]] **implements** this entity · reported · contribution = LinkedIn engineering contributed masking support. · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-5bf6c3aee428|Advancing Generative Recommendation Inference]]
