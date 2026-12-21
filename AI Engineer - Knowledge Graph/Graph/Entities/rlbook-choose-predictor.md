---
type: kg-entity
kg_id: rlbook-choose-predictor
entity_kind: experiment
aliases: ["You Are the Predictor example"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# You Are the Predictor example

Eight episodes of a simple Markov reward process contrast empirical return averages with a fitted transition model.

## Outgoing

- **has value** The batch contains one A→B transition at 0, six B terminations with reward 1 and two with reward 0. B has value 3/4. The maximum-likelihood model makes A→B certain and yields V(A)=3/4, whereas the sole observed return from A is 0 and batch Monte Carlo fits that value. · illustration · example = 6.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-cc2a0d252be3|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/batch-td-certainty-equivalence|Batch TD certainty equivalence]] **observed in** this entity · illustration · fitted model = Transition frequencies and mean observed rewards conditional on the transitions · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-98b8c4816b71|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-927b8c17c3ce|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
