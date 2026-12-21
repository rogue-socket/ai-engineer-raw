---
type: kg-entity
kg_id: grpo-sequence-clipped-loss
entity_kind: rule
aliases: ["Clipped sequence-level policy-gradient objective"]
tags: ["kg/rule", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Clipped sequence-level policy-gradient objective

Use the lower of the unclipped and clipped policy-ratio-weighted advantage in the maximization objective.

## Outgoing

- **has value** L_clip=−meanᵢ min(rᵢAᵢ, clip(rᵢ,1−ε,1+ε)Aᵢ) · description · listing = 7.8 · example = Illustrative clipped loss −2.3998, mean raw ratio 5.6106. · note = Clips favorable changes to the surrogate; clipping does not impose a hard bound on every actual parameter update. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-8a956b09be21|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-policy-ratio|Policy probability ratio]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-4fffc6dd5bd2|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dapo|DAPO]] **modifies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-74469833f496|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-a54f99d83b75|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gspo|Group Sequence Policy Optimization (GSPO)]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-52af6d1e0d2d|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-clip-ratio-run|Raschka’s clipped policy ratio training run]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-01757ded201e|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-7-8|Listing 7.8 — Computing the clipped policy gradient loss]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-aff0615c8658|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
