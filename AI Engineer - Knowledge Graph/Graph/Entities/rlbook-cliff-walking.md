---
type: kg-entity
kg_id: rlbook-cliff-walking
entity_kind: experiment
aliases: ["Sutton and Barto cliff-walking comparison"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Sutton and Barto cliff-walking comparison

Investigates Sarsa, Q-learning and Expected Sarsa under exploration.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-9f1067f4983a|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-923b977f5d8d|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-1274516a0417|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-06971f6b3a92|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-59a2db6047f6|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-8ec12b401557|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Figure 6.3 plots interim return over 100 episodes and asymptotic return over 100,000 episodes versus α, with ε=.1. Expected Sarsa avoids the sampled-action variance of Sarsa. In this deterministic-transition task it performs well through α=1. · illustration · figure = 6.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-0440311abfe7|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** With ε=.1 and undiscounted return, ordinary steps cost −1 and falling costs −100 and sends the agent to start. The greedy Q-learning path follows the cliff edge, but ε exploration lowers its online reward. Sarsa learns a longer path with safer exploratory outcomes. The graph compares return per episode for 500 episodes. · illustration · example = 6.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-9d0b1053d6d9|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
