---
type: kg-entity
kg_id: raschka-self-consistency-vote
entity_kind: implementation
aliases: ["self_consistency_vote"]
tags: ["kg/implementation", "topic/reasoning-models", "topic/inference-time-scaling"]
---
# self_consistency_vote

Sample outputs, extract final answers, count identical candidates and return the most frequent when unique.

## Outgoing

- **has value** Sample independent solutions sequentially or in parallel, optionally seed round i with seed+i+1, extract short answers using the boxed-number fallback, store full and short answers, count strings and group indices for selection. Return None on a tie. Five samples at T=.8, p=.9 and seed 123 are [83,22,54,83,61], unique mode 83, even without an absolute majority. With CoT prompts all five give 83. · description · listing = 4.17 · figures = 4.17–4.18 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-78820aa71d7c|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-self-consistency|Self-consistency sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-427ff91d1e01|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-extract-final-candidate|extract_final_candidate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-ada185e48ad4|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-generate-top-p-cache|generate_text_top_p_stream_cache]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-3f3d8fd23df1|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-4-17|Listing 4.17 — Text generation with top-p filtering]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-bf0506b5d91d|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
