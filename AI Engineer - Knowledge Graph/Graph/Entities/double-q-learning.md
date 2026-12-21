---
type: kg-entity
kg_id: double-q-learning
entity_kind: method
aliases: ["Double Q-learning"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Double Q-learning

Use separate estimates for choosing the greedy next action and evaluating it, with randomly alternating tables.

## Outgoing

- **has value** If the coin selects i, update Qᵢ(S,A) toward R+γQⱼ(S′,argmaxₐQᵢ(S′,a)), j≠i. Select behavior actions using Q₁+Q₂. · definition · equation = 6.10 · listing = Double Q-learning · frequency = Each estimate receives an update with probability .5. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-0d8f583a5f04|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/maximization-bias|Maximization bias]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-0374c43eb632|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] · description · scope = A random choice of update table, with one table selecting and the other evaluating the greedy next action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-611d642bbf8d|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
