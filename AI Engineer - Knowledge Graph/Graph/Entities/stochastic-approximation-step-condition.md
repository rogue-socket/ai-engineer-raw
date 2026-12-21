---
type: kg-entity
kg_id: stochastic-approximation-step-condition
entity_kind: rule
aliases: ["Stochastic approximation step-size conditions"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Stochastic approximation step-size conditions

Under appropriate stationary assumptions, step sizes sum to infinity while their squares sum to a finite amount.

## Outgoing

- **has value** Σₙ αₙ(a)=∞ and Σₙ αₙ(a)²<∞ · definition · equation = 2.7 · scope = The sample mean step size 1/n satisfies both; a positive constant step size fails square summability and can track drift. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-73b4be4ef016|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-average-action-value|Sample-average value estimate]] · description · mechanism = Divergent total step ensures old conditions can be overcome and square-summability makes eventual steps sufficiently small. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-04e22d9d1542|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-60bb7d89795d|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
