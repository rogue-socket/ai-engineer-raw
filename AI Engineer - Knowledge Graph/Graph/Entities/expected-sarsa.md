---
type: kg-entity
kg_id: expected-sarsa
entity_kind: method
aliases: ["Expected Sarsa"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Expected Sarsa

Use the expected successor action value under the target policy in a one-step update.

## Outgoing

- **has value** George John, 1994 · reported · context = Earlier published algorithm called Q-learning by its author · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-cbd635f4d95c|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)V̄ₜ(Sₜ₊₁)+λₜ₊₁Gₜ₊₁^{λa}]; V̄ₜ(s)=Σₐπ(a∣s)q̂(s,a,wₜ) · definition · equations = 12.20 and 12.21 · scope = Expected Sarsa with action-value λ-return · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-52b9f8996128|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γΣₐπ(a∣Sₜ₊₁)Q(Sₜ₊₁,a)−Q(Sₜ,Aₜ)] · definition · equation = 6.9 · effect = Eliminates variance from drawing the successor action, conditional on the observed successor. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-44e3e77b820e|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** The next-action branches are averaged according to π in Expected Sarsa and maximized in Q-learning. A greedy target makes the latter a special case. · description · figure = 6.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-846244f24caf|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** r + γ Σ_a′ π(a′ given s′)Q(s′,a′) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-018835e930d0|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-58ab4ab76fb2|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-9f1067f4983a|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-923b977f5d8d|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
