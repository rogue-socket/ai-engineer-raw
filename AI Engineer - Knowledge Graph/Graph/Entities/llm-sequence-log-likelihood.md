---
type: kg-entity
kg_id: llm-sequence-log-likelihood
entity_kind: concept
aliases: ["Sequence log likelihood"]
tags: ["kg/concept", "topic/reasoning-models"]
---
# Sequence log likelihood

Sum of token log probabilities of a fixed sequence.

## Outgoing

- **has value** log Pθ(x₁:T)=Σₜ₌₁ᵀlog Pθ(xₜ∣x₁:t−1) · description · figure = 5.16 · reason = Log turns products into sums and avoids underflow from extremely small products. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-0cf481296f64|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-kl-surrogate|Sampled sequence-level KL surrogate]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-e09cfbbb8192|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-calc-next-token-logprobas|calc_next_token_logprobas]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch05#^a-242561907c12|Raschka · Inference-time scaling via self-refinement (PDF 161–203)]]
