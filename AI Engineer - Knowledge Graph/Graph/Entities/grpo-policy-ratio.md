---
type: kg-entity
kg_id: grpo-policy-ratio
entity_kind: concept
aliases: ["Policy probability ratio"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Policy probability ratio

Ratio of current-policy to behavior-policy probability for an observed completion.

## Outgoing

- **has value** rᵢ=exp(ℓ_new(yᵢ)−ℓ_old(yᵢ)); r_clip=clip(rᵢ,1−ε,1+ε) · description · listings = 7.6–7.7 · figure = 7.12 · example = Ratios [20.0855,1.2214,.1353,1], ε=10 gives [11,1.2214,.1353,1]. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-6a5e7fda2716|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-old-policy|Old rollout policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-4273781e0117|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-5f4fb91500d8|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-sequence-clipped-loss|Clipped sequence-level policy-gradient objective]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-4fffc6dd5bd2|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gspo|Group Sequence Policy Optimization (GSPO)]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-b546ac87edfd|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-7-7|Listing 7.7 — Computing policy ratios and clipped policy ratios]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-1b2bae2dfa25|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
