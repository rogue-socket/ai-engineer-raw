---
type: kg-entity
kg_id: raschka-qwen3-model-scaling
entity_kind: experiment
aliases: ["Qwen3 dense model size comparison"]
tags: ["kg/experiment", "topic/reasoning-models"]
---
# Qwen3 dense model size comparison

Architecture and bfloat16 weight-memory estimates for dense checkpoints of multiple sizes.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-0-6b-base|Qwen3 0.6B base]] · description · size = 0.6B · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-4cb73165a5c4|Raschka · Using larger LLMs (PDF 383–389)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-1-7b|Qwen3 1.7B]] · description · size = 1.7B · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-e1ddcf08b20a|Raschka · Using larger LLMs (PDF 383–389)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-14b|Qwen3 14B]] · description · size = 14B · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-dacdcddb9688|Raschka · Using larger LLMs (PDF 383–389)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-32b|Qwen3 32B]] · description · size = 32B · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-8afbe3442749|Raschka · Using larger LLMs (PDF 383–389)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-4b|Qwen3-4B]] · description · size = 4B · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-b25e3b1862b7|Raschka · Using larger LLMs (PDF 383–389)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-8b|Qwen3 8B]] · description · size = 8B · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-a54f64ea1773|Raschka · Using larger LLMs (PDF 383–389)]]
- **has value** Dense sizes 0.6/1.7/4/8/14/32B have embedding widths [1024,2048,2560,4096,5120,5120], block counts [28,28,32,28,40,64], query heads [16,16,32,32,40,64], FF hidden widths [3072,6144,9728,12288,17408,25600]. Estimated BF16 weight memory for 1.7/4/8/14/32B [3.4,8,16,28,64] GB; actual runtime consumes additional activations, buffers, KV cache and potentially duplicate tensors when loading. Same dense architecture pattern; MoE variants need a different implementation. · description · tables = D.1–D.2 · figure = D.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appd#^a-8415ac0b9417|Raschka · Using larger LLMs (PDF 383–389)]]
