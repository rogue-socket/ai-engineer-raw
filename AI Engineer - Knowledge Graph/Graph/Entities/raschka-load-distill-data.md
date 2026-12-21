---
type: kg-entity
kg_id: raschka-load-distill-data
entity_kind: implementation
aliases: ["load_distill_data"]
tags: ["kg/implementation", "topic/post-training"]
---
# load_distill_data

Load a selected synthetic teacher-data partition locally or from a companion URL.

## Outgoing

- **has value** Load local partition JSON if available, otherwise download selected partition from Hugging Face under rasbt/math_distill, with backup URL and optional local caching. · description · listing = 8.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-5ad7ab09ee6e|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **has value** Loader uses json and requests plus pathlib. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-43c0e47e15ea|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-distill-dataset|DeepSeek-R1 MATH distillation dataset]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-8f713d66f024|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-8-1|Listing 8.1 — Loading the distilled MATH training split]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-4a81f9bf8ee3|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
