---
type: kg-entity
kg_id: llm-batch-early-stop
entity_kind: method
aliases: ["Early-stop batched generation"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Early-stop batched generation

Remove finished sequences from the active generation batch after EOS.

## Outgoing

- **has value** Regular generate_text_basic_batched_cache forces completed rows to generate EOS until all finish, then truncates extra results. The _stop variant removes completed rows from the active batch and reduces unnecessary decoding work; conceptually the three strategies are sequential, fixed batch and shrinking active batch. · description · figure = E.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-70a69364c5fa|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-eos-token|End-of-sequence token]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appe#^a-5114b3849414|Raschka · Batching and throughput-oriented execution (PDF 390–401)]]
