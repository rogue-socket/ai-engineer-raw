---
type: kg-entity
kg_id: grouped-query-attention
entity_kind: method
aliases: ["Grouped-query attention (GQA)"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Grouped-query attention (GQA)

Share keys and values among groups of query heads.

## Outgoing

- **has value** group_size=n_query_heads/n_kv_groups; attention(Q,K,V)=softmax((QKᵀ)/√d_head + causal_mask)V · description · listing = C.4 · figure = C.5 · implementation = Project query heads separately, fewer key/value groups, RMS-normalize Q and K if enabled, apply RoPE, concatenate new cached K,V, repeat groups across query heads, calculate masked scaled scores and weighted values, merge heads, project output. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-b7e05f9e20e8|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/qk-normalization|Query-key normalization]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-6769ccd883b6|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rotary-position-embeddings|Rotary position embeddings (RoPE)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-f48be658434d|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-transformer-block|Qwen3 TransformerBlock]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-9b24bf0b5497|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-c-4|Listing C.4 — Grouped query attention]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-3f39fa1f7fb2|Raschka · Qwen3 LLM source code (PDF 361–382)]]
