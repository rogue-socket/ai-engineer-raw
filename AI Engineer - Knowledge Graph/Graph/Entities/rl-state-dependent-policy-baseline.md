---
type: kg-entity
kg_id: rl-state-dependent-policy-baseline
entity_kind: concept
aliases: ["State-dependent policy-gradient baseline"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# State-dependent policy-gradient baseline

A state-dependent or constant value subtracted from sampled returns without changing the expected policy gradient.

## Outgoing

- **has value** Williams 1987 and 1992 · reported · scope = The chapter cites later optimal-baseline analyses and work arguing for corrected action-dependent baselines. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-3e28743d0eb2|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **uses** this entity · definition · constraint = Must be independent of sampled action at the given state to preserve the expected gradient. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-972ee22c5ff4|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
