---
type: kg-entity
kg_id: raschka-format-run
entity_kind: experiment
aliases: ["Raschka’s format-reward training run"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/post-training"]
---
# Raschka’s format-reward training run

Evaluates additional reasoning delimiters as a reward signal on the official reasoning model.

## Outgoing

- **has value** With the official reasoning variant already familiar with think tokens, full-format reward weight 1 can cause the average reward to appear stable while evaluation accuracy and answer length decline; very high format reward is compatible with wrong answers. Reduce weight to .1 or condition on correctness. With inner_epochs=1 and KL coefficient=0, the ratio begins at 1 and normalized advantages sum to zero, so scalar loss is zero despite possible nonzero gradients. · reported · figures = 7.19–7.20 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-5c59f8d6f0ad|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-format-reward|Auxiliary reasoning format reward]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-ca4a341eda75|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
