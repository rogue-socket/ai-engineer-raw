---
type: kg-entity
kg_id: mixed-precision-quantization
entity_kind: method
aliases: ["Mixed-precision quantization"]
tags: ["kg/method", "topic/post-training", "topic/evaluation"]
---
# Mixed-precision quantization

Use different numeric precision for different model tensors.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/quantization-error|Quantization error]] · recommendation · inputs = Weight or activation error helps identify precision-sensitive tensors. · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-322615697dfd|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1-1-58-gguf|Unsloth DeepSeek-R1 1.58-bit GGUF]] **applies** this entity · reported · bit label = 1.58-bit mixed-precision variant, sensitive tensors retained at higher precision · [[AI Engineer - Knowledge Graph/Graph/Sources/han-rl-kernels-quantization-2025#^a-9d2911d755c4|Reinforcement Learning, Kernels, Reasoning, Quantization & Agents]]
