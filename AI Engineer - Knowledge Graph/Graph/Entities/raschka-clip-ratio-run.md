---
type: kg-entity
kg_id: raschka-clip-ratio-run
entity_kind: experiment
aliases: ["Raschka’s clipped policy ratio training run"]
tags: ["kg/experiment", "topic/post-training"]
---
# Raschka’s clipped policy ratio training run

Illustrates stabilization from a sequence-clipped policy objective.

## Outgoing

- **has value** Run the companion clipped-ratio script for 500 steps with max 1024 new tokens. The plotted run shows improved stability and no visible reward or evaluation-accuracy drop around step 400 relative to the previous no-clipping run. · observation · figure = 7.13 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-7b8bb9c3c447|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-sequence-clipped-loss|Clipped sequence-level policy-gradient objective]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-01757ded201e|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
