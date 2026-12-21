---
type: kg-entity
kg_id: raschka-distillation-workflow
entity_kind: process
aliases: ["Reasoning distillation workflow"]
tags: ["kg/process", "topic/post-training"]
---
# Reasoning distillation workflow

Generate teacher traces, prepare and filter datasets, train student with answer-only cross-entropy, evaluate.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-evaluate|Evaluate student checkpoints]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-47695022ebe2|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-generate|Generate teacher demonstration data]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-b64539d333fb|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-split|Filter and split examples]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-9674af1ffb7b|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-tokenize|Build tokenized examples]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-74945d1b28da|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-train|Train student parameters]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-c039976680d3|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-hard-distillation|Hard distillation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-3b3b486d868f|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
