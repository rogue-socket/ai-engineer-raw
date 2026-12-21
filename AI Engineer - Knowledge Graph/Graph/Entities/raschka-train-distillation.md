---
type: kg-entity
kg_id: raschka-train-distillation
entity_kind: implementation
aliases: ["train_distillation"]
tags: ["kg/implementation", "topic/post-training"]
---
# train_distillation

Shuffle prepared examples per epoch, update parameters, periodically validate and save checkpoints.

## Outgoing

- **has value** Initialize student with pretrained base weights and reasoning tokenizer. Create AdamW; shuffle example order at each epoch with a fixed seed, zero gradients, compute answer-only CE, backward, optional gradient clipping, optimizer step, evaluate every log interval, append CSV and save checkpoints each epoch. Tiny demo trains 10 examples and evaluates 10 for two epochs, lr 5e−6, grad clip 1, log every 5; losses decrease. · description · listings = 8.8, 8.13–8.14 · figure = 8.15 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-e28fc5a027b9|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-training-epoch|Training epoch]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-db5ddb478cde|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-compute-example-loss|compute_example_loss]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-1498b7bf59c3|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-evaluate-distill-examples|evaluate_examples]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-a60647b83551|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-train|Train student parameters]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-ff10aee8d94b|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-8-13|Listing 8.13 — Implementing the distillation training loop]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-e4024305b60e|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
