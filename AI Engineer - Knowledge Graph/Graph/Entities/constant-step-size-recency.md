---
type: kg-entity
kg_id: constant-step-size-recency
entity_kind: method
aliases: ["Constant-step-size recency weighting"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Constant-step-size recency weighting

Use a constant gain so recent samples contribute more heavily than older ones.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] · recommendation · scope = Nonstationary rewards. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-087cf8f84f6d|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** Q(n+1) = Q(n) + α[R(n) − Q(n)], with 0 < α ≤ 1 · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-50f70973db16|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** Qₙ₊₁=Qₙ+α(Rₙ−Qₙ)=(1−α)ⁿQ₁+Σᵢ₌₁ⁿ α(1−α)ⁿ⁻ⁱRᵢ · definition · equations = 2.5–2.6 · scope = Constant step size creates exponentially decaying weight on past observations and initialization. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-28fdaa6472dc|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-nonstationary-testbed|Nonstationary bandit testbed exercise]] · proposal · scope = Repeat the parameter comparison on nonstationary runs of 200,000 steps, measuring average reward over the last 100,000 steps. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-c5ea565fd191|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
