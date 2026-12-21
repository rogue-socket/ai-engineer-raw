---
type: kg-entity
kg_id: llm-kv-cache
entity_kind: method
aliases: ["Key-value cache"]
tags: ["kg/method", "topic/model-serving"]
---
# Key-value cache

Retain attention keys and values for previously processed positions during autoregressive decoding.

## Outgoing

- **has value** Initialize KVCache for all transformer layers and reset cached model state. Prefill the full input once, then pass only the newly selected token each step while attending to stored keys and values. This avoids repeated earlier-token projections, with the text giving a rough quadratic-to-linear comparison for cumulative decoding work. Full attention cost still depends on growing context length. · description · listing = 2.4 · figure = 2.16 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-583b9300243a|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-autoregressive-decoding|Autoregressive LLM decoding]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-d0fa271a9341|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-text-basic-stream-cache|generate_text_basic_stream_cache]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-ca7a75048ad4|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-sample-response|sample_response]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-1fbac3ab0594|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-inference-speed-experiment|Qwen3 0.6B generation speed comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-31ce5d202fb1|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3-kv-cache|Qwen3 KVCache]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-c17b34852aed|Raschka · Qwen3 LLM source code (PDF 361–382)]]
