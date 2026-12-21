---
type: kg-entity
kg_id: batch-td-certainty-equivalence
entity_kind: concept
aliases: ["Batch TD certainty equivalence"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Batch TD certainty equivalence

Under batch training TD(0) targets value under the maximum-likelihood Markov model fit to the batch.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-batch-monte-carlo|Batch Monte Carlo prediction]] · observation · scope = Batch TD fits the maximum-likelihood model's value; direct computation can require quadratic storage in the state count. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-05d0cb0e1132|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Apply accumulated updates to the fixed dataset repeatedly until convergence. With a small enough step size the converged value is independent of the step size. Figure 6.2 compares methods as new walks enter the batch and shows lower RMS error for batch TD(0). · description · example = 6.3 · figure = 6.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-39e6aef2aca1|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** The fitted Markov model’s value is the batch TD solution. Monte Carlo minimizes squared error to observed returns. TD can approach the certainty-equivalence estimate incrementally with linear computation rather than explicitly solving a model. · description · scope = Tabular batch comparison · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-9b7278d77e53|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-choose-predictor|You Are the Predictor example]] · illustration · fitted model = Transition frequencies and mean observed rewards conditional on the transitions · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-98b8c4816b71|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **has outcome** this entity · description · scope = Batch prediction from fixed experience; different target than minimizing squared observed returns in MC. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-03d719c1da78|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
