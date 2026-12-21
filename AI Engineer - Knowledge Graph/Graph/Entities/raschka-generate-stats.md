---
type: kg-entity
kg_id: raschka-generate-stats
entity_kind: implementation
aliases: ["generate_stats"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# generate_stats

Measures generation time, tokens per second and available accelerator memory statistics.

## Outgoing

- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-token-throughput|Token generation throughput]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-c8439eb76072|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
- **has value** Calculate elapsed time and generated-ID count divided by duration; report supported GPU memory measurements through PyTorch CUDA/XPU functions. For the Mac Mini M4 CPU example the regular stream takes 7.94 seconds at five tokens per second. · description · listing = 2.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-0485398d32d1|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-2-3|Listing 2.3 — Token generation speed and memory usage]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch02#^a-0d723e438e0b|Raschka · Generating text with a pretrained LLM (PDF 43–81)]]
