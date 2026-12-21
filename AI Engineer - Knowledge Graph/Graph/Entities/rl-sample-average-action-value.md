---
type: kg-entity
kg_id: rl-sample-average-action-value
entity_kind: method
aliases: ["Sample-average value estimate"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Sample-average value estimate

Mean of the rewards observed for a given action, with a default estimate before the first reward.

## Outgoing

- **has constraint** Observations of the action accumulate under the stationary reward distribution. · description · result = The law of large numbers gives convergence of the sample mean when the number of observations tends to infinity. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-4b8ac09c738c|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** Qₜ(a)=Σᵢ₌₁ᵗ⁻¹ Rᵢ·1{Aᵢ=a}/Σᵢ₌₁ᵗ⁻¹ 1{Aᵢ=a} · definition · equation = 2.1 · scope = Use a default estimate when the denominator is zero. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-63bcbb96c7d4|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **implements** this entity · description · storage = Current estimate and count · update cost = Constant per observed reward · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-1e70e8d90f85|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/stochastic-approximation-step-condition|Stochastic approximation step-size conditions]] **supports** this entity · description · mechanism = Divergent total step ensures old conditions can be overcome and square-summability makes eventual steps sufficiently small. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-04e22d9d1542|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
