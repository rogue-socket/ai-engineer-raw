---
type: kg-entity
kg_id: raschka-math-distill-dataset
entity_kind: dataset
aliases: ["DeepSeek-R1 MATH distillation dataset"]
tags: ["kg/dataset", "topic/post-training"]
---
# DeepSeek-R1 MATH distillation dataset

Teacher-generated reasoning traces and final answers for 12,000 nonoverlapping MATH problems.

## Outgoing

- **has value** Teacher DeepSeek-R1 with 671B parameters generates solutions for 12,000 MATH prompts via OpenRouter. The book reports ~$50 API cost, 107 MB JSON, 90.6% teacher correctness on training problems and 91.2% on MATH-500. Each row has problem, gtruth_answer, message_thinking and message_content. Distillation targets teacher traces and answers; RLVR instead computes reward against a reference answer. · reported · figures = 8.4–8.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-efceb0c36150|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1|DeepSeek-R1]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-afa378f91184|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/math-full-minus-math500|MATH training subset excluding MATH-500]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-ca1053687c77|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-distill-generate|Generate teacher demonstration data]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-07b7bd2835e7|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-load-distill-data|load_distill_data]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-8f713d66f024|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
