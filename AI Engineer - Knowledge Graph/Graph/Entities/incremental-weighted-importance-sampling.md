---
type: kg-entity
kg_id: incremental-weighted-importance-sampling
entity_kind: implementation
aliases: ["Incremental weighted importance sampling"]
tags: ["kg/implementation", "topic/reinforcement-learning"]
---
# Incremental weighted importance sampling

Maintains a cumulative weight and a running importance-weighted mean instead of storing returns.

## Outgoing

- **has value** Vₙ = (Σₖ₌₁^{n−1} WₖGₖ)/(Σₖ₌₁^{n−1} Wₖ); Cₙ = Σₖ₌₁ⁿ Wₖ; Vₙ₊₁ = Vₙ + (Wₙ/Cₙ)(Gₙ−Vₙ) · definition · equations = 5.7–5.8 · initialization = C₀=0 and V₁ arbitrary. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-d649c61688b7|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-caa9da8e71ff|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-control|Off-policy Monte Carlo control]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-2d1d9dbd0656|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-prediction|Off-policy Monte Carlo prediction]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-a284ce51c5e6|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
