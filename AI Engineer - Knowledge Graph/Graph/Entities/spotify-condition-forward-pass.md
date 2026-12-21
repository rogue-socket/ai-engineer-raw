---
type: kg-entity
kg_id: spotify-condition-forward-pass
entity_kind: step
aliases: ["Place soft token in model input"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Place soft token in model input

Pass the projected user representation before the forward pass.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/soft-token-personalization|Soft-token personalization]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-b068dc608a6f|Advancing Generative Recommendation Inference]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-decode-beams|Decode candidate token beams]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-25dcc6b85b0d|Advancing Generative Recommendation Inference]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-a1942df52c4f|Advancing Generative Recommendation Inference]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-project-embedding|Project a user embedding]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-257791cc5aa3|Advancing Generative Recommendation Inference]]
