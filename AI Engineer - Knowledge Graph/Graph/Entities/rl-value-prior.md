---
type: kg-entity
kg_id: rl-value-prior
entity_kind: implementation
aliases: ["Value-function prior"]
tags: ["kg/implementation", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Value-function prior

Adds an initial guess to the parameterized value function to guide learning while preserving the reward signal.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sparse-reward|Sparse reward problem]] · recommendation · scope = Optimistic or informed initialization may guide discovery; faster learning is not guaranteed. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-93c07f383b4f|Sutton and Barto · Frontiers (PDF 481–502)]]
- **has value** v̂(s,w)=wᵀx(s)+v₀(s) with initial w=0 · definition · equation = 17.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-e21bba550c27|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-potential-based-shaping|Potential-based reward shaping]] **compares** this entity · reported · scope = Ng, Harada and Russell 1999 proposed potential-based shaping; equivalence to initializing values is cited to Wiewiora 2003 under matching assumptions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-2e27ead24462|Sutton and Barto · Frontiers (PDF 481–502)]]
