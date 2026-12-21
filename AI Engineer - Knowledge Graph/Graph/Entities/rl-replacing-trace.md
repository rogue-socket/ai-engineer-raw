---
type: kg-entity
kg_id: rl-replacing-trace
entity_kind: rule
aliases: ["Replacing trace"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Replacing trace

A tabular or binary-feature trace that resets active components to one.

## Outgoing

- **has value** zᵢ,ₜ=1 if xᵢ,ₜ=1, otherwise γλzᵢ,ₜ₋₁ · definition · equation = 12.12 · condition = Binary features or tabular state representation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-dba7bbbd3e2a|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-87946d7b34fe|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **uses** this entity · definition · scope = Binary features allow choice between adding one to active trace entries and replacing them by one. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-473a67231a5c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
