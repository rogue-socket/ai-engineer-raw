---
type: kg-entity
kg_id: monte-carlo-on-policy-control
entity_kind: method
aliases: ["On-policy Monte Carlo control"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation"]
---
# On-policy Monte Carlo control

Estimate visited pairs and improve a persistent exploratory policy using its own experience.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] · description · scope = With an ε-soft policy, greedification reallocates probability within the ε-soft family. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-575ba4c9342c|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** Generate episodes using an ε-soft policy. Update Q as the average first-visit return for each pair, select one maximizing action at the updated state, and give it probability 1−ε+ε/|A(s)|. Give every other action ε/|A(s)|. · description · listing = On-policy first-visit MC control · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-cafb4d329748|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-soft-policy|Epsilon-soft policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f4d1d6caee2d|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-epsilon-soft-proof|Policy improvement for ε-soft policies]] **supports** this entity · description · condition = ε-soft starting policy and ε-greedy policy improvement · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-a166d3492f9a|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
