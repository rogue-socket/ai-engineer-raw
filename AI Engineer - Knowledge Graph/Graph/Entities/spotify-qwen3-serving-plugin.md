---
type: kg-entity
kg_id: spotify-qwen3-serving-plugin
entity_kind: implementation
aliases: ["Spotify Qwen3 TensorRT LLM plugin"]
tags: ["kg/implementation", "topic/reasoning-models", "topic/model-serving"]
---
# Spotify Qwen3 TensorRT LLM plugin

External Qwen3 extension accepts a user vector via multimodal parameters and implements soft tokens.

## Outgoing

- **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-out-of-tree-models|TensorRT LLM external model support]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-e54e7ef0bd6e|Advancing Generative Recommendation Inference]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/soft-token-personalization|Soft-token personalization]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-a89091402196|Advancing Generative Recommendation Inference]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/trtllm-embedding-input|TensorRT LLM multimodal embedding input]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-20d79f53a600|Advancing Generative Recommendation Inference]]
