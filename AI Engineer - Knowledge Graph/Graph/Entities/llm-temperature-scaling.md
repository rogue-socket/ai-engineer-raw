---
type: kg-entity
kg_id: llm-temperature-scaling
entity_kind: method
aliases: ["Temperature scaling for token sampling"]
tags: ["kg/method", "topic/inference-time-scaling"]
---
# Temperature scaling for token sampling

Scale next-token logits before softmax to control sampling diversity.

## Outgoing

- **has value** z′ᵢ=zᵢ/T, T>0; pᵢ=e^(zᵢ/T)/Σⱼe^(zⱼ/T) · description · listings = 4.3–4.6 · meaning = T=1 preserves logits; T<1 sharpens token probabilities; T>1 flattens them. Implement T=0 as greedy separately. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-89f9bfd4f8ae|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-logits|LLM logits]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-409a9e2436f6|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-softmax|Softmax]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-31a2115724ca|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-self-consistency|Self-consistency sampling]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-70e211a68db0|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-temp-cache|generate_text_temp_stream_cache]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-18f458bd87be|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-top-p-cache|generate_text_top_p_stream_cache]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-8355d96ef559|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-4-4|Listing 4.4 — Rescaling next-token scores via temperature scaling]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-314bcbd716c9|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
