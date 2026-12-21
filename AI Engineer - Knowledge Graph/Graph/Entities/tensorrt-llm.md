---
type: kg-entity
kg_id: tensorrt-llm
entity_kind: implementation
aliases: ["TensorRT LLM"]
tags: ["kg/implementation", "topic/model-serving"]
---
# TensorRT LLM

NVIDIA serving engine receiving support for Spotify's beam search, scoring, and personalization.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-embedding-input|TensorRT LLM multimodal embedding input]] · reported · release = v1.3.0rc0 · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-9b1253dae103|Advancing Generative Recommendation Inference]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-multiple-beams|TensorRT LLM multiple beam sequences]] · reported · release = v1.2.0rc3 · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-8ab792ef336b|Advancing Generative Recommendation Inference]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-out-of-tree-models|TensorRT LLM external model support]] · reported · release = v1.2.0rc4 · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-b887826016b4|Advancing Generative Recommendation Inference]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-pytorch-sampler|TensorRT LLM PyTorch sampler]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-d15cfaedb7a1|Advancing Generative Recommendation Inference]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-score-api|TensorRT LLM multi-item score API]] · reported · release = v1.3.0rc20 · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-6b0dc93b8836|Advancing Generative Recommendation Inference]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/beam-search|Beam search]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-48af8ca9b257|Advancing Generative Recommendation Inference]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/candidate-log-probability-scoring|Candidate log-probability scoring]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-6dc3a78e9ffa|Advancing Generative Recommendation Inference]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/soft-token-personalization|Soft-token personalization]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-f130fbbac573|Advancing Generative Recommendation Inference]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-trtllm-cost-measurement|Spotify TensorRT LLM cost comparison]] **evaluates** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-645a9c1b624b|Advancing Generative Recommendation Inference]]
