---
type: kg-entity
kg_id: rl-monte-carlo-state-independence
entity_kind: concept
aliases: ["State-local Monte Carlo estimates"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/value-estimation"]
---
# State-local Monte Carlo estimates

The estimate for a state uses returns from that state, independently of estimates for other states in the tabular case.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **uses** this entity · description · condition = Estimate a state from a sample of complete returns · consequence = No bootstrapping from neighboring value estimates and no need to estimate unrelated states. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-2dade3ffe451|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
