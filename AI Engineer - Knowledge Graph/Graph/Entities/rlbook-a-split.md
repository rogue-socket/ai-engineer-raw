---
type: kg-entity
kg_id: rlbook-a-split
entity_kind: experiment
aliases: ["Sutton and Barto A-split counterexample"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/verification"]
---
# Sutton and Barto A-split counterexample

Stochastic branching demonstrates that minimizing sampled TD squared error can distort correct values.

## Outgoing

- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-td-error|Mean square TD error]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-9bb3ebf713c6|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-td-error|Mean square TD error]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-085195715cc6|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** A starts each episode and branches to B or C with equal probability at reward 0. B then yields 1 and C 0. True values are (.5,1,0), but naive residual-gradient minimizes TDE at (.5,.75,.25), with 1/16 versus 1/8 for the true values. · illustration · example = 11.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-81ace7e644a9|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Dayan 1992; Sutton et al. 2009a · reported · scope = Earliest example and the two textbook forms respectively. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-c58358ae0b2f|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
