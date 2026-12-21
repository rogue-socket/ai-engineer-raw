---
type: kg-entity
kg_id: spotify-beam-workflow
entity_kind: process
aliases: ["Spotify personalized beam generation"]
tags: ["kg/process", "topic/search-recommendations"]
---
# Spotify personalized beam generation

Produce podcast catalog candidates from model-token beams conditioned on user context.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/generative-recommendation|Generative recommendation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-5f1ccb0a1a8f|Advancing Generative Recommendation Inference]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-condition-forward-pass|Place soft token in model input]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-a1942df52c4f|Advancing Generative Recommendation Inference]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-decode-beams|Decode candidate token beams]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-b815ddf893bc|Advancing Generative Recommendation Inference]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-project-embedding|Project a user embedding]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-2d03e7b30363|Advancing Generative Recommendation Inference]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-resolve-catalog-id|Resolve generated catalog identifier]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-a0b91d9780ce|Advancing Generative Recommendation Inference]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/soft-token-personalization|Soft-token personalization]] · description · basis = Spotify Research Embedding to Prefix. · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-357506dcb737|Advancing Generative Recommendation Inference]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-personalized-lm|Spotify Large Personalized Language Model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-6e3b86ebb208|Advancing Generative Recommendation Inference]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/vllm|vLLM]] · reported · scope = Initial engine for Spotify podcast beam generation from January 2026. · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-61f42e8775f9|Advancing Generative Recommendation Inference]]
