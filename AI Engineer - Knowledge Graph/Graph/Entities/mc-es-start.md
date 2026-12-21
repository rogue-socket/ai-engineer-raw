---
type: kg-entity
kg_id: mc-es-start
entity_kind: step
aliases: ["Sample a starting state and action"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Sample a starting state and action

Give every feasible state-action pair nonzero probability of selection at the start.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-generate|Generate a complete episode]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-eeea30989185|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-greedy|Make the current policy greedy]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · condition = Generate another training episode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-14f19020b0c5|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-d9803593247f|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
