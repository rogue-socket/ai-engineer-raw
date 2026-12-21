---
type: kg-entity
kg_id: mc-es-greedy
entity_kind: step
aliases: ["Make the current policy greedy"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Make the current policy greedy

Choose the estimated best action for updated states.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-start|Sample a starting state and action]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · condition = Generate another training episode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-14f19020b0c5|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-update|Update first-visit action values]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-903f1e726373|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-7e7281da2629|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
