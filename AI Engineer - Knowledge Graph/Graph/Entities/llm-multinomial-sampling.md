---
type: kg-entity
kg_id: llm-multinomial-sampling
entity_kind: method
aliases: ["Multinomial token sampling"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Multinomial token sampling

Draw a token from its categorical probability vector.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-softmax|Softmax]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-73ab01ce2308|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **has value** torch.multinomial draws indices proportional to probability. A 70%,20%,10% token distribution produces corresponding long-run frequencies. count_samples draws with replacement, uses bincount, and reports repeated token IDs. At T=5 the example generates many unrelated tokens. At .35 and seed 123, Berlin occurs 435/1000 times with model probability about .42. · description · listing = 4.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-3537a466fbda|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-temp-cache|generate_text_temp_stream_cache]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-49ae680958b8|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
