---
type: kg-entity
kg_id: spotify-project-embedding
entity_kind: step
aliases: ["Project a user embedding"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Project a user embedding

Construct a soft token in the model input space.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-user-embedding|Spotify user embedding]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-312a39ae8a29|Advancing Generative Recommendation Inference]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-condition-forward-pass|Place soft token in model input]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-257791cc5aa3|Advancing Generative Recommendation Inference]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-2d03e7b30363|Advancing Generative Recommendation Inference]]
