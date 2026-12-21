---
type: kg-entity
kg_id: raschka-top-p-filter
entity_kind: implementation
aliases: ["top_p_filter"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# top_p_filter

Apply sorted cumulative-probability masking and renormalization.

## Outgoing

- **has value** For sorted pᵢ, keep i if Σⱼ<ᵢpⱼ<top_p; always keep first. Renormalize each retained pᵢ by Σ retained pⱼ. · description · listing = 4.15 · edge case = Return probabilities unchanged for None or p≥1. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-4952d0768f81|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **has value** The code guarantees at least the leading sorted token when top_p≤0, scatters remaining probabilities to original indices and renormalizes. · description · listing = 4.15 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-daa26b193c29|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-top-p-sampling|Top-p (nucleus) sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-a951fb340eab|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-top-p-cache|generate_text_top_p_stream_cache]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-cee08c3e6ca1|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-4-15|Listing 4.15 — Top-p filtering function]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-4b0a568c3bd9|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
