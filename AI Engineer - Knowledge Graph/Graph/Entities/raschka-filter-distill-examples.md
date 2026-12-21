---
type: kg-entity
kg_id: raschka-filter-distill-examples
entity_kind: implementation
aliases: ["filter_examples_by_max_len"]
tags: ["kg/implementation", "topic/post-training"]
---
# filter_examples_by_max_len

Keep complete examples within a chosen maximum token length.

## Outgoing

- **has value** Inspect sequence lengths: before filtering average 2946 tokens, shortest 236, longest 42005. Retain only examples of total ≤2048 tokens: printed count 6695 of 12,000 (5305 removed), mean 1180, min 236, max 2048. Shuffle with random.Random(123), designate first 25 for validation and remaining 6670 for training. MATH-500 remains held-out separately. · description · listings = 8.5–8.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-d4253658a05f|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-split|Filter and split examples]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-2a98072a1da8|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-8-6|Listing 8.6 — Filtering long examples]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-c8e41e2891d0|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
