---
type: kg-entity
kg_id: rotary-position-embeddings
entity_kind: method
aliases: ["Rotary position embeddings (RoPE)"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Rotary position embeddings (RoPE)

Rotate query and key dimensions according to token positions to encode relative position.

## Outgoing

- **has value** For frequency ωⱼ=θ^(−2j/d), angle at position t is tωⱼ. Apply pair rotation with cos and sin; split-halves implementation combines x·cos and concatenated (−second_half,first_half)·sin. · description · listing = C.3 · condition = Even head dimension; offset cosine/sine tables by cached start position. Interleaved and split-halves layouts pair dimensions differently. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-4f5a14bdb012|Raschka · Qwen3 LLM source code (PDF 361–382)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grouped-query-attention|Grouped-query attention (GQA)]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-f48be658434d|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/qwen3-transformer-block|Qwen3 TransformerBlock]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-6c1ca7446403|Raschka · Qwen3 LLM source code (PDF 361–382)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-c-3|Listing C.3 — RoPE functions]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appc#^a-bcda65e27cb3|Raschka · Qwen3 LLM source code (PDF 361–382)]]
