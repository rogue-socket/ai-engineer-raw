---
type: kg-entity
kg_id: raschka-generate-top-p-cache
entity_kind: implementation
aliases: ["generate_text_top_p_stream_cache"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# generate_text_top_p_stream_cache

KV-cached decoding with temperature, multinomial sampling and optional top-p filtering.

## Outgoing

- **has value** Insert top_p_filter between softmax and multinomial sampling in the cached temperature decoder. At T=.35 and p=.8 in the Berlin example, lower-probability Munich and Hamburg disappear. At temperature .5 and top_p=.8 in the equation example, the model samples incorrect 18. Filtering helps coherence but does not guarantee correctness. · description · listing = 4.16 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-5bb91d5d55ff|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-temperature-scaling|Temperature scaling for token sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-8355d96ef559|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-top-p-filter|top_p_filter]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-cee08c3e6ca1|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-4-16|Listing 4.16 — Text generation with top-p filtering]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-0e47c9b3c741|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-self-consistency-vote|self_consistency_vote]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-3f3d8fd23df1|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
