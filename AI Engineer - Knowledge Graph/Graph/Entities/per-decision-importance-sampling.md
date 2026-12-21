---
type: kg-entity
kg_id: per-decision-importance-sampling
entity_kind: method
aliases: ["Per-decision importance sampling"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Per-decision importance sampling

Correct each reward term using only the prefix likelihood ratio relevant to that reward.

## Outgoing

- **has value** E_b[π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ) ∣ Sₖ] = 1; E_b[ρₜ:T−1Rₜ₊ₖ] = E_b[ρₜ:t+k−1 Rₜ₊ₖ] · definition · equations = 5.11–5.14 · idea = Condition away ratios after the actions that produced the reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-1abc03a25e85|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** G̃ₜ = Σₖ₌₁^{T−t} γ^{k−1}ρₜ:t+k−1 Rₜ₊ₖ; V(s) = |T(s)|⁻¹ Σₜ∈T(s) G̃ₜ · definition · equation = 5.15 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-96f4079de8bf|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-bae915e28c01|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-5ec1d47a9a8a|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
