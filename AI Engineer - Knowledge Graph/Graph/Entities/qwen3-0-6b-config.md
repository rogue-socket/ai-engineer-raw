---
type: kg-entity
kg_id: qwen3-0-6b-config
entity_kind: artifact
aliases: ["QWEN_CONFIG_06_B"]
tags: ["kg/artifact", "topic/reasoning-models"]
---
# QWEN_CONFIG_06_B

Architecture configuration of the Qwen3 0.6B implementation used by the book.

## Outgoing

- **has value** vocab_size=151936, context_length=40960, emb_dim=1024, n_heads=16, n_layers=28, hidden_dim=3072, head_dim=128, qk_norm=True, n_kv_groups=8, rope_base=1000000.0, dtype=bfloat16. Source distinguishes training length 32768 and supported 40960 including prompt allocation; recommends avoiding unnecessary context-extension methods for short sequences. · description · listing = C.7 · figure = C.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-a8e6e88735a3|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-qwen3|Raschka’s PyTorch Qwen3 implementation]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-971ebfb7752e|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-c-7|Listing C.7 — Qwen3 0.6B configuration]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-3cbf6c7d5b3c|Raschka · Qwen3 LLM source code (PDF 361–382)]]
