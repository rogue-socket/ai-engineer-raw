---
type: kg-entity
kg_id: spotify-resolve-catalog-id
entity_kind: step
aliases: ["Resolve generated catalog identifier"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Resolve generated catalog identifier

Map the output token sequence to a catalog item.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-item-id|Semantic item identifier]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-496fb5da844b|Advancing Generative Recommendation Inference]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-a0b91d9780ce|Advancing Generative Recommendation Inference]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-decode-beams|Decode candidate token beams]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-03e8e4d3b27b|Advancing Generative Recommendation Inference]]
