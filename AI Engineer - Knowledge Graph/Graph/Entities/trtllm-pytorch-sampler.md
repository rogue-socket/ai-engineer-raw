---
type: kg-entity
kg_id: trtllm-pytorch-sampler
entity_kind: implementation
aliases: ["TensorRT LLM PyTorch sampler"]
tags: ["kg/implementation", "topic/model-serving"]
---
# TensorRT LLM PyTorch sampler

Sampler hosts GPU beam search with overlap scheduling.

## Outgoing

- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/host-orchestrated-beam-cost|Host-side beam scheduling overhead]] · reported · mechanism = Beam logic in the sampler and scheduling overlap favor GPU utilization. · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-28aac0841785|Advancing Generative Recommendation Inference]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/tensorrt-llm|TensorRT LLM]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/spotify-nvidia-generative-recs#^a-d15cfaedb7a1|Advancing Generative Recommendation Inference]]
