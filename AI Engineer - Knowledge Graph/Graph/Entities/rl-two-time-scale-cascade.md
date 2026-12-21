---
type: kg-entity
kg_id: rl-two-time-scale-cascade
entity_kind: process
aliases: ["Two-time-scale Gradient-TD cascade"]
tags: ["kg/process", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Two-time-scale Gradient-TD cascade

Learn the correction weights on a faster time scale than the primary value weights.

## Outgoing

- **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gradient-td-auxiliary-weights|Gradient-TD correction weights]] · description · condition = In a two-time-scale proof, the secondary weights learn faster, so the primary update treats them as approximately converged. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-23216460a9d1|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-03051f3b5753|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-8aa4a28c9517|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
