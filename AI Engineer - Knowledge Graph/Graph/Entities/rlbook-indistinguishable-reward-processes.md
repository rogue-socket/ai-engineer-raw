---
type: kg-entity
kg_id: rlbook-indistinguishable-reward-processes
entity_kind: experiment
aliases: ["Indistinguishable reward processes"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Indistinguishable reward processes

Paired Markov reward processes that agree on observed feature and reward trajectories while differing in underlying objectives.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-ef35247f679d|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** One process has a single state emitting reward 0 or 2 with equal probability. A second has two indistinguishable states with deterministic reward 0 or 2 according to current state and uniform successors. Both produce the same observed reward distribution and feature x=1. For γ=0 and w=1, VE is 0 or 1 respectively, but the minimizing w is 1 in both. · illustration · result = Value error can differ while the observable process and optimal approximation agree. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-05176a286faa|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
