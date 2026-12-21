---
type: kg-entity
kg_id: spotify-decode-beams
entity_kind: step
aliases: ["Decode candidate token beams"]
tags: ["kg/step", "topic/model-serving"]
---
# Decode candidate token beams

Search high probability token sequences.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/beam-search|Beam search]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-594b3e61fa7f|Advancing Generative Recommendation Inference]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-resolve-catalog-id|Resolve generated catalog identifier]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-03e8e4d3b27b|Advancing Generative Recommendation Inference]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-item-id|Semantic item identifier]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-b3da2b9a547b|Advancing Generative Recommendation Inference]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-b815ddf893bc|Advancing Generative Recommendation Inference]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-condition-forward-pass|Place soft token in model input]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-25dcc6b85b0d|Advancing Generative Recommendation Inference]]
