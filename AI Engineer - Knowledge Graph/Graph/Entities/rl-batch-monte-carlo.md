---
type: kg-entity
kg_id: rl-batch-monte-carlo
entity_kind: implementation
aliases: ["Batch Monte Carlo prediction"]
tags: ["kg/implementation", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Batch Monte Carlo prediction

Repeatedly applies return-based increments to a fixed set of episodes to estimate each visited state's mean return.

## Outgoing

- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · condition = Fixed experience, repeated small steps until convergence · objective = Minimum squared error against observed returns. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-6d887ce51a34|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/batch-td-certainty-equivalence|Batch TD certainty equivalence]] **compares** this entity · observation · scope = Batch TD fits the maximum-likelihood model's value; direct computation can require quadratic storage in the state count. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-05d0cb0e1132|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
