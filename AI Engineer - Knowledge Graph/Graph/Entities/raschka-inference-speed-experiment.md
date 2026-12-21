---
type: kg-entity
kg_id: raschka-inference-speed-experiment
entity_kind: experiment
aliases: ["Qwen3 0.6B generation speed comparison"]
tags: ["kg/experiment", "topic/reasoning-models", "topic/evaluation", "topic/model-serving"]
---
# Qwen3 0.6B generation speed comparison

Measures greedy decoding with caching and compilation across Mac Mini M4 and H100 devices.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-kv-cache|Key-value cache]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-31ce5d202fb1|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/pytorch-model-compilation|PyTorch model compilation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-0b9f36a9e12d|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3|Raschka’s PyTorch Qwen3 implementation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-8b11a50b1882|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-token-throughput|Token generation throughput]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-f3501f268c1a|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **has value** Table 2.1 tokens/s ordered regular, compiled regular, cache, compiled cache: M4 CPU [5,6,28,68]; M4 GPU [27,43,41,71]; H100 [51,164,48,141]. H100 memory in GB [1.55,1.81,1.52,1.81]. Batch size 1. The cache dynamically grows via torch.cat for memory efficiency, whereas preallocation of ~40,000 positions can improve GPU utilization at higher memory cost. A larger model or batched workload changes these comparisons. · reported · table = 2.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-334b5a8d6ffe|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **has value** The cached generation returns the same text, taking 1.40 seconds at 29 tokens/s versus 5 tokens/s without cache on the Mac Mini M4 CPU. · observation · scope = Single prompt, greedy decoding · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-5258d10cb96c|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
