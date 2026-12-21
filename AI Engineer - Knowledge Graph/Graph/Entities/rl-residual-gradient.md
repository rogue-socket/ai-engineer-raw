---
type: kg-entity
kg_id: rl-residual-gradient
entity_kind: method
aliases: ["Residual-gradient algorithm"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Residual-gradient algorithm

Minimize an objective based on the Bellman residual using appropriate independent transition samples for a true gradient.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-double-sampling|Independent double-sampling requirement]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-681b66d138e3|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** For the Bellman-error step, w′=w−αE_b[ρₜδₜ∣Sₜ] E_b[ρₜ∇δₜ∣Sₜ]. · definition · scope = Gradient of squared expected TD error · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-b67aff7c49cc|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** The naive TDE step is w′=w+αρₜδₜ[∇v̂(Sₜ,w)−γ∇v̂(Sₜ₊₁,w)]. · definition · equation = 11.23 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-1f9099f46755|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-a217e2d8eae7|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-double-sampling|Independent double-sampling requirement]] · description · scope = In stochastic dynamics, independent conditional successor draws are needed to estimate the product of expectations without bias. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-895bb9c0e88c|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-presplit|Sutton and Barto A-presplit example]] **evaluates** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-cf3c280d0c55|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
