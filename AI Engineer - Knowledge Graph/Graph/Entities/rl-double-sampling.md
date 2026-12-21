---
type: kg-entity
kg_id: rl-double-sampling
entity_kind: rule
aliases: ["Independent double-sampling requirement"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Independent double-sampling requirement

An unbiased estimate of a product of Bellman expectations can require independent outcomes from the same state.

## Outgoing

- **has value** An unbiased estimate of the product of conditional means needs independent successor draws from the same underlying state, or a deterministic transition where successor variability is absent. Standard sequential interaction gives one transition per visit. Model access can provide the extra draw. · description · section = 11.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-8a048ce9b16b|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] **has constraint** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-681b66d138e3|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] **requires** this entity · description · scope = In stochastic dynamics, independent conditional successor draws are needed to estimate the product of expectations without bias. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-895bb9c0e88c|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
