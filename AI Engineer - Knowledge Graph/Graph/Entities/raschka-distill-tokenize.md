---
type: kg-entity
kg_id: raschka-distill-tokenize
entity_kind: step
aliases: ["Build tokenized examples"]
tags: ["kg/step", "topic/post-training"]
---
# Build tokenized examples

Format prompt and teacher response, concatenate IDs and record prompt length.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-split|Filter and split examples]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-0120355c600a|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-build-distill-examples|build_examples]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-97f43d91e3d7|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-generate|Generate teacher demonstration data]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-61ad02070900|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-74945d1b28da|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
