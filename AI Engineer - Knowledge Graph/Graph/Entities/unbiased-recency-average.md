---
type: kg-entity
kg_id: unbiased-recency-average
entity_kind: method
aliases: ["Unbiased constant-step-size trick"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Unbiased constant-step-size trick

Normalizes a constant step size by a running trace to remove initial-value weight.

## Outgoing

- **has value** ō₀=0; ōₙ=ōₙ₋₁+α(1−ōₙ₋₁); βₙ=α/ōₙ · definition · equations = 2.8–2.9 · scope = The first update has β₁=1, eliminating the initial estimate's weight. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-91b40fee14ea|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
