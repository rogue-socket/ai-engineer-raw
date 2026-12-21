---
type: kg-entity
kg_id: multi-head-attention
entity_kind: method
aliases: ["Multihead attention"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Multihead attention

Use separate projected query, key and value heads.

## Outgoing

- **has value** Individual heads use distinct keys/values; grouped-query shares one pair across several queries (two in the figure), reducing key/value weights and bandwidth during decoding. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-15137614f907|Raschka · Qwen3 LLM source code (PDF 361–382)]]
