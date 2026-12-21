---
type: kg-entity
kg_id: spotify-personalized-lm
entity_kind: model
aliases: ["Spotify Large Personalized Language Model"]
tags: ["kg/model", "topic/search-recommendations"]
---
# Spotify Large Personalized Language Model

Model described for direct generation of recommendation candidates and personalized scores.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/generative-recommendation|Generative recommendation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-78a25a401656|Advancing Generative Recommendation Inference]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/prompt-text-personalization|Text-history personalization]] · reported · scope = Sparingly, such as short recent activity. · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-44eb2fc0f5ab|Advancing Generative Recommendation Inference]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-6e3b86ebb208|Advancing Generative Recommendation Inference]]
