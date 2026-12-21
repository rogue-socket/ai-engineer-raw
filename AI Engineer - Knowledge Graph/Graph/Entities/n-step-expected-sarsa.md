---
type: kg-entity
kg_id: n-step-expected-sarsa
entity_kind: method
aliases: ["n-step Expected Sarsa"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# n-step Expected Sarsa

Use sampled rewards and a terminal expectation over actions at the bootstrap state.

## Outgoing

- **has value** Gₜ:ₜ₊ₙ = Σᵢ₌₁ⁿ γ^{i−1}Rₜ₊ᵢ + γⁿV̄ₜ₊ₙ₋₁(Sₜ₊ₙ), V̄ₖ(s)=Σₐπ(a∣s)Qₖ(s,a) · definition · equations = 7.7–7.8 · terminal = Use the complete return if horizon reaches termination. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-9e6432d2e73e|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-87fb1e2c46c9|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
