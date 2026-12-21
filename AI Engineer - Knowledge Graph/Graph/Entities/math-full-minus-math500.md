---
type: kg-entity
kg_id: math-full-minus-math500
entity_kind: dataset
aliases: ["MATH training subset excluding MATH-500"]
tags: ["kg/dataset", "topic/post-training"]
---
# MATH training subset excluding MATH-500

The 12,000 problems of the full MATH dataset outside the 500 evaluation problems.

## Outgoing

- **has value** Full MATH has about 12,500 entries, partitioned into the 500-problem evaluation subset and 12,000 nonoverlapping training examples. Training consumes problem and answer fields, allowing alternate reasoning paths independent of worked solution text. The loader reads local math_train.json or downloads a companion JSON file with backup URL. The example’s correct answer is 6. · description · listing = 6.3 · figure = 6.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-1cabff387ad5|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/math-dataset|MATH]] **contains** this entity · description · scope = Full dataset from which book’s nonoverlapping split is formed. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appa#^a-bff2f276c333|Raschka · References and further reading (PDF 330–338)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-no-kl-experiment|Qwen3 0.6B simplified GRPO training experiment]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-1eaa2bc57a2a|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-load-math-train|load_math_train]] **produces** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-2012c77b8e56|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-math-distill-dataset|DeepSeek-R1 MATH distillation dataset]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-ca1053687c77|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
