---
type: kg-entity
kg_id: raschka-distill-generate
entity_kind: step
aliases: ["Generate teacher demonstration data"]
tags: ["kg/step", "topic/post-training"]
---
# Generate teacher demonstration data

Obtain reasoning traces and answers for nonoverlapping training prompts.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-tokenize|Build tokenized examples]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-61ad02070900|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-distill-dataset|DeepSeek-R1 MATH distillation dataset]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-07b7bd2835e7|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distillation-workflow|Reasoning distillation workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-b64539d333fb|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
