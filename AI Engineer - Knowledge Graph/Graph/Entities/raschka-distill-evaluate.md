---
type: kg-entity
kg_id: raschka-distill-evaluate
entity_kind: step
aliases: ["Evaluate student checkpoints"]
tags: ["kg/step", "topic/post-training", "topic/evaluation"]
---
# Evaluate student checkpoints

Use validation loss and held-out MATH-500 verification accuracy.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-evaluate-math500-stream|evaluate_math500_stream]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-d61b80519d0b|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-train|Train student parameters]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-7c3867c64e8d|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-47695022ebe2|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
