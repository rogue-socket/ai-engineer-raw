---
type: kg-entity
kg_id: upper-confidence-bound-bandit
entity_kind: method
aliases: ["Upper-confidence-bound action selection"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/bandits"]
---
# Upper-confidence-bound action selection

Choose the arm with its largest estimated value plus a count-based uncertainty bonus.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-e8d5175cc2b1|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · mechanism = Use current estimates and sampling counts to explore promising actions with uncertain values. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-2c4ce6b25b7e|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** A(t) = argmax_a [Q(t,a) + c √(ln(t)/N(t,a))] · definition · condition = Handle untried arms as maximizers. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-79fc76b0a60e|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** Aₜ∈argmaxₐ[Qₜ(a)+c√(ln(t)/Nₜ(a))] · definition · equation = 2.10 · scope = Treat any untried arm as a maximizer; bonus grows if the arm is skipped and falls when its count increases. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-1c81ed647b47|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** UCB1 · reported · attribution = Auer, Cesa-Bianchi, and Fischer, 2002 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-1c445a4eb25e|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-daf9b8e1a79b|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **evaluates** this entity · observation · figure = 2.4 · scope = UCB c=2 outperforms ε=.1 after its initial untried-arm phase in this test. The book asks why the spike at step 11 reverses. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-9a6622c1dec0|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
