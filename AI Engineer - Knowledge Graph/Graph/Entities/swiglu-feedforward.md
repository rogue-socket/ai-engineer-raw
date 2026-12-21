---
type: kg-entity
kg_id: swiglu-feedforward
entity_kind: method
aliases: ["SwiGLU feedforward module"]
tags: ["kg/method", "topic/reasoning-models"]
---
# SwiGLU feedforward module

Apply SiLU to one input projection, multiply elementwise by a second projection, then project back.

## Outgoing

- **has value** FF(x)=W₃[SiLU(W₁x)⊙W₂x] · description · listing = C.2 · figure = C.3 · example = d=1024, hidden=3072, three matrices total 9,437,184 weights vs 12,582,912 for two matrices of assumed double hidden width. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-6b0b234a48f4|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/silu-activation|SiLU (Swish) activation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-3eba9dee0d1b|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-transformer-block|Qwen3 TransformerBlock]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-3fb1be59475a|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-c-2|Listing C.2 — Qwen3’s feedforward module]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-22d6fc9a124f|Raschka · Qwen3 LLM source code (PDF 361–382)]]
