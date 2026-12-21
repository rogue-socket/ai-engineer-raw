---
type: kg-entity
kg_id: grpo-kl-importance-weighting
entity_kind: method
aliases: ["Importance-weighted KL surrogate"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Importance-weighted KL surrogate

Reweight observed sequence log-probability differences by the current-to-rollout-policy probability ratio.

## Outgoing

- **has value** L_KL=β meanᵢ[exp(ℓ_newᵢ−ℓ_oldᵢ)(ℓ_newᵢ−ℓ_refᵢ)] · description · condition = Off-policy samples are drawn by the old rollout policy; weighting adjusts the expectation toward the current policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-5ccada01a15d|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-d3d1f273b1d2|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-v3-2|DeepSeek-V3.2]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-b4bcc766381e|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
