---
type: kg-entity
kg_id: semi-gradient-sarsa
entity_kind: method
aliases: ["Episodic semi-gradient Sarsa"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Episodic semi-gradient Sarsa

Adapt the action-value weights using a sampled next action and a semi-gradient update.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-e4b7487074c1|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-linear-sarsa-bounded-region|Bounded region for linear ε-greedy Sarsa]] · reported · scope = Linear, ε-greedy formulation and the convergence discussion cited to Gordon. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-9b9c7a47455a|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** At each step choose the current and successor actions according to an ε-greedy policy over q̂. Bootstrap from the selected successor pair except at termination, where reward itself is the target, and then carry that state and action forward. · description · listing = Episodic Semi-gradient Sarsa · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-c502ee1a0ef4|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** wₜ₊₁=wₜ+α[Uₜ−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ); Uₜ=Rₜ₊₁+γq̂(Sₜ₊₁,Aₜ₊₁,wₜ) · definition · equations = 10.1–10.2 · terminal = Successor value is zero at termination. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-5d7efe35fc9f|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-9cdb6938d930|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **evaluates** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-3f3e44f207b4|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
