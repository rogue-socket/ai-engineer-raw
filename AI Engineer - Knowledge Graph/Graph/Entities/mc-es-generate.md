---
type: kg-entity
kg_id: mc-es-generate
entity_kind: step
aliases: ["Generate a complete episode"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Generate a complete episode

Execute the sampled start and follow the current policy through termination.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-update|Update first-visit action values]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-8ed283b4b6a9|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-start|Sample a starting state and action]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-eeea30989185|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-d446f428a1b8|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
