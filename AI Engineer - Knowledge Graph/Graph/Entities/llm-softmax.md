---
type: kg-entity
kg_id: llm-softmax
entity_kind: method
aliases: ["Softmax"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Softmax

Normalize logits to a probability vector via exponentiation and normalization.

## Outgoing

- **has value** Exponentiate and normalize rescaled logits over the vocabulary. The Berlin example has 151,936 candidates, with Berlin index 19,846. At high T=5 the top probability is about .0003; reduced temperature concentrates mass strongly. Use torch.softmax for numerical stability. · description · figure = 4.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-b46b951ac1c1|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-multinomial-sampling|Multinomial token sampling]] **consumes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-73ab01ce2308|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-temperature-scaling|Temperature scaling for token sampling]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-31a2115724ca|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
