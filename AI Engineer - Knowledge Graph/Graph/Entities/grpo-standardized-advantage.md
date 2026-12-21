---
type: kg-entity
kg_id: grpo-standardized-advantage
entity_kind: concept
aliases: ["Group-standardized advantage"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Group-standardized advantage

Subtract a prompt group’s mean reward and divide by its standard deviation plus a stabilizing constant.

## Outgoing

- **has value** Aᵢ=(rᵢ−mean_group(r))/(std_group(r)+10⁻⁴) · description · listing = 6.8 · sample = Rewards [1,1,0,0] produce [0.8659,0.8659,−0.8659,−0.8659] using PyTorch sample standard deviation. · condition = Equal rewards produce zero advantage and zero simplified policy-gradient signal. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-dd9e8e74a9ff|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **has value** Equal reward groups give zero centered signal for every rollout, including both all-zero and all-one groups. The exercise explains why prompts whose outcomes have no relative difference are uninformative to the simplified policy loss. · description · solution = 6.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-3c0027894aa9|Raschka · Exercise solutions (PDF 339–360)]]
- **has value** Figure’s formula uses reward mean μ_r, standard deviation σ_r and a small ε to protect division by zero. The implementation uses ε=0.0001. · description · listing = 6.8 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-6a2aa4b7143e|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-v3-2|DeepSeek-V3.2]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-ecca51acf3a0|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dr-grpo|Dr. GRPO]] **modifies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-1f42f09b9e6a|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-768c8734797c|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-advantage-step|Compute grouped advantages]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-c4cee7125193|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-6-8|Listing 6.8 — Calculating advantages]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-6abac98400af|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
