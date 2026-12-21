---
type: kg-entity
kg_id: rl-bellman-operator
entity_kind: method
aliases: ["Bellman operator for a policy"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Bellman operator for a policy

Map a value estimate to the one-step expected reward plus expected discounted successor estimate.

## Outgoing

- **has value** (Bπv)(s)=Σₐπ(a∣s)Σₛ′,ᵣ p(s′,r∣s,a)[r+γv(s′)]; vπ=Bπvπ · definition · equations = 11.16, 11.20–11.21 · meaning = A full expected backup for every state. The true value is its fixed point. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-135f29ecbd40|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-60d696d40fac|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-742c370fa63a|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-lambda-operator|TD(λ) operator]] **uses** this entity · reported · notation = The book's B_π is commonly T_π; its λ generalization is T^(λ). · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-70492ca9743b|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
