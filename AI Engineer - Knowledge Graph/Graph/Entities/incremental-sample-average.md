---
type: kg-entity
kg_id: incremental-sample-average
entity_kind: method
aliases: ["Incremental sample averaging"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Incremental sample averaging

Update the estimated mean of observed rewards using step size equal to one over the new sample count.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/stochastic-approximation-step-condition|Stochastic approximation step-size conditions]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-60bb7d89795d|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** Estimate ← old estimate + step size × (target − old estimate). · description · scope = For a simple ε-greedy bandit, update only the selected arm and use the reciprocal of its updated count. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-64e2146fd105|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** Q(n+1) = Q(n) + (1/n)[R(n) − Q(n)] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-f99ac8b276fc|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** Qₙ₊₁=Qₙ+(Rₙ−Qₙ)/n · definition · equation = 2.3 · scope = Add Rₙ to the accumulated sum (n−1)Qₙ then divide by n; prior estimate cancels on the first observation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-53b7b03fd1b7|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-average-action-value|Sample-average value estimate]] · description · storage = Current estimate and count · update cost = Constant per observed reward · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-1e70e8d90f85|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-048744e8f269|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-update-arm|Update selected arm estimate]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-af0db3c5b7b8|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
