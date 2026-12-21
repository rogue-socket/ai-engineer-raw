---
type: kg-entity
kg_id: greedy-action-selection
entity_kind: method
aliases: ["Greedy action selection"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Greedy action selection

Chooses an action tied for the highest current estimated value.

## Outgoing

- **has value** Aₜ∈argmaxₐ Qₜ(a) · definition · equation = 2.2 · ties = Break ties arbitrarily or randomly. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-1ce309694107|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · definition · selection = Select any maximizing action, breaking ties arbitrarily. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-13953914e9af|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/double-q-learning|Double Q-learning]] **uses** this entity · description · scope = A random choice of update table, with one table selecting and the other evaluating the greedy next action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-611d642bbf8d|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] **uses** this entity · definition · condition = Greedy selection with probability 1−ε, otherwise sample an action uniformly. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-6e137a3a58d4|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-on-policy-control|On-policy Monte Carlo control]] **applies** this entity · description · scope = With an ε-soft policy, greedification reallocates probability within the ε-soft family. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-575ba4c9342c|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
