---
type: kg-entity
kg_id: silu-activation
entity_kind: method
aliases: ["SiLU (Swish) activation"]
tags: ["kg/method", "topic/reasoning-models"]
---
# SiLU (Swish) activation

Smooth activation x·sigmoid(x).

## Outgoing

- **has value** SiLU(x)=x/(1+exp(−x)) · description · figure = C.4 · property = Smooth near zero; cheaper to evaluate than exact GELU in the book’s comparison. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-1837b4fba30b|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/swiglu-feedforward|SwiGLU feedforward module]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-3eba9dee0d1b|Raschka · Qwen3 LLM source code (PDF 361–382)]]
