---
type: kg-entity
kg_id: rl-policy-improvement
entity_kind: method
aliases: ["Policy improvement"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Policy improvement

Produce a policy that chooses actions greedy with respect to existing values.

## Outgoing

- **has value** π′(s)∈argmaxₐ Σₛ′,ᵣp(s′,r∣s,a)[r+γvπ(s′)] · definition · scope = If values of greedy improvement and old policy agree, they satisfy the optimality equation. In stochastic policies probability can be distributed among maximizing actions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-2b91d5eb524a|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement-theorem|Policy improvement theorem]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-a4868b262383|Sutton and Barto · Dynamic Programming (PDF 95–112)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-8957c73348a9|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch04#^a-dd63420a7ea1|Sutton and Barto · Dynamic Programming (PDF 95–112)]]
