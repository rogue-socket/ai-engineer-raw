---
type: kg-entity
kg_id: llm-answer-only-cross-entropy
entity_kind: rule
aliases: ["Answer-only cross-entropy"]
tags: ["kg/rule", "topic/reasoning-models"]
---
# Answer-only cross-entropy

Mean negative log probability of teacher answer tokens conditioned on prompt and previous answer tokens.

## Outgoing

- **has value** CE(q,y)=−(1/T)Σₜ log pθ(yₜ∣q,y₍<t₎) · description · listings = 8.9–8.11 · figure = 8.13 · calculation = Compare shifted logits and teacher answer target IDs, beginning at index max(prompt_len−1,0); example mean cross-entropy about 1.68. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-40b7835d8c84|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-average-answer-logprob|Mean conditional answer log probability]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-d96fc2b1d1c5|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-compute-example-loss|compute_example_loss]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-f5ea8988b819|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
