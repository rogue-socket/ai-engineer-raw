---
type: kg-entity
kg_id: raschka-distill-train
entity_kind: step
aliases: ["Train student parameters"]
tags: ["kg/step", "topic/post-training"]
---
# Train student parameters

Apply answer-only cross-entropy and optimization across epochs.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-evaluate|Evaluate student checkpoints]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-7c3867c64e8d|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-train-distillation|train_distillation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-ff10aee8d94b|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-split|Filter and split examples]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-9326fa38e760|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-c039976680d3|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
