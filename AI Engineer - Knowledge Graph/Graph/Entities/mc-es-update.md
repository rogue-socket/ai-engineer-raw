---
type: kg-entity
kg_id: mc-es-update
entity_kind: step
aliases: ["Update first-visit action values"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Update first-visit action values

Traverse the return backward and update the estimate for the first encounter of each pair.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-greedy|Make the current policy greedy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-903f1e726373|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-generate|Generate a complete episode]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-8ed283b4b6a9|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-21e6306926ef|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
