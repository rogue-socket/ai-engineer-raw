---
type: kg-entity
kg_id: raschka-conditional-format-experiment
entity_kind: experiment
aliases: ["Conditional format reward experiment"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/evaluation"]
---
# Conditional format reward experiment

Award a format bonus only for correct responses.

## Outgoing

- **has value** Multiply format reward by binary correctness reward when conditional_reward is enabled. The supplied log using --conditional_reward exhibits an accuracy/reward crash followed by recovery. Mean format reward closely matches average correctness, so the learned delimiter behavior remains intact when answering correctly. Entropy increase still suggests potential instability. · observation · solution = 7.2 · figures = B.1–B.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-dea457fc9c52|Raschka · Exercise solutions (PDF 339–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-format-reward|Auxiliary reasoning format reward]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-04edd5d86779|Raschka · Exercise solutions (PDF 339–360)]]
