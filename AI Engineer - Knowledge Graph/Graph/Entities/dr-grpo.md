---
type: kg-entity
kg_id: dr-grpo
entity_kind: method
aliases: ["Dr. GRPO"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Dr. GRPO

GRPO modification addressing normalization biases and considering omission of KL regularization.

## Outgoing

- **has value** Center rewards by group mean without dividing by reward standard deviation; the notes also discuss dropping KL. · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-a04f152c62a0|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-kl-surrogate|Sampled sequence-level KL surrogate]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-3efe8ae6d3f5|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-standardized-advantage|Group-standardized advantage]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-1f42f09b9e6a|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
