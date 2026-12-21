---
type: kg-entity
kg_id: raschka-distill-split
entity_kind: step
aliases: ["Filter and split examples"]
tags: ["kg/step", "topic/post-training"]
---
# Filter and split examples

Filter long sequences, shuffle, partition train and validation.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-train|Train student parameters]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-9326fa38e760|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-filter-distill-examples|filter_examples_by_max_len]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-2a98072a1da8|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-tokenize|Build tokenized examples]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-0120355c600a|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-9674af1ffb7b|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
