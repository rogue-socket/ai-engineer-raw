---
type: kg-entity
kg_id: discounting-aware-importance-sampling
entity_kind: method
aliases: ["Discounting-aware importance sampling"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Discounting-aware importance sampling

Treat discount through weighted partial returns and truncate likelihood products correspondingly.

## Outgoing

- **has value** For a 100-step episode with γ=0, the return is the first reward. Ratios after the first action needlessly contribute variance while preserving expectation. · description · example = Early reward with a long later trajectory · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-ab23c48dc65b|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** Gₜ = (1−γ)Σₕ₌ₜ₊₁^{T−1} γ^{h−t−1} Ḡₜ:ₕ + γ^{T−t−1}Ḡₜ:T, where Ḡₜ:ₕ = Σₖ₌ₜ₊₁ʰ Rₖ · definition · scope = Return decomposition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-65b6e2571f4f|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** Weight each flat partial return ending at h by the ratio through action h−1 and its discount coefficient. Divide the resulting sum by the visit count for ordinary sampling or by the sum of the coefficient-weighted ratios for weighted sampling. At γ=1 these recover the original estimators. · description · equations = 5.9–5.10 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-2451abc9c3b7|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-importance-weight-variance|Importance weight variance]] · description · scope = Discounted returns with later independent ratios that add variance without changing the expected update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-bde90ce93f47|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f081afc1811c|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
