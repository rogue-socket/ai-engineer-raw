---
type: kg-entity
kg_id: optimistic-initial-values
entity_kind: method
aliases: ["Optimistic initial action values"]
tags: ["kg/method", "topic/bandits"]
---
# Optimistic initial action values

Seed estimates above realistic rewards so greedy selections initially visit underestimated alternatives.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · limitation = Initial exploration is temporary and does not by itself adapt to later changes. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-a7f1f82b1d09|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · observation · figure = 2.3 · scope = Greedy Q₁=+5 versus ε=.1 with Q₁=0, both α=.1. Optimistic values start above observed rewards, encouraging initial trials; this temporary bonus is unsuited to changes late in learning. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-01450b468fc8|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **evaluates** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-3feb96feb425|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
