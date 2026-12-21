---
type: kg-entity
kg_id: llm-answer-entropy
entity_kind: metric
aliases: ["Mean answer-token entropy"]
tags: ["kg/metric", "topic/reasoning-models"]
---
# Mean answer-token entropy

Average entropy across positions predicting generated answer tokens.

## Outgoing

- **has value** H̄=(1/T)Σₜ H(pθ(·∣x,y₍<t₎)) · description · listing = 7.5 · meaning = Compute from unmodified model probabilities at answer positions. Sampling-temperature adjustment changes the sampling distribution, not the intrinsic unscaled model entropy. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-2e75d008e2e8|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-metric-tracking|GRPO training metric tracking]] **has metric** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-88941a95ca5e|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-sequence-logprob-entropy|sequence_logprob_and_entropy]] **has metric** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-71ad3cca6b78|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
