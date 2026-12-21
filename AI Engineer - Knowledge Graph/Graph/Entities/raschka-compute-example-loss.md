---
type: kg-entity
kg_id: raschka-compute-example-loss
entity_kind: implementation
aliases: ["compute_example_loss"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# compute_example_loss

Compute answer-only cross-entropy for a shifted token sequence.

## Outgoing

- **has value** The helper returns PyTorch cross_entropy(answer_logits, answer_targets), verified against the earlier example under no_grad to return 1.68. · description · listing = 8.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-aaaec744252e|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-answer-only-cross-entropy|Answer-only cross-entropy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-f5ea8988b819|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-8-11|Listing 8.11 — Defining the loss for one distillation example]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-16f4e7367134|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-train-distillation|train_distillation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-1498b7bf59c3|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
