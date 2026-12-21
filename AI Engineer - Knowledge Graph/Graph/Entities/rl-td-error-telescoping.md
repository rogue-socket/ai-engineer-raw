---
type: kg-entity
kg_id: rl-td-error-telescoping
entity_kind: rule
aliases: ["Return error as a sum of TD errors"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Return error as a sum of TD errors

With fixed value estimates within an episode, discounted TD errors sum to the difference between return and current estimate.

## Outgoing

- **has value** δₜ = Rₜ₊₁+γV(Sₜ₊₁)−V(Sₜ); Gₜ−V(Sₜ)=Σₖ₌ₜ^{T−1}γ^{k−t}δₖ · definition · equations = 6.5–6.6 · condition = V is fixed during the episode and V(terminal)=0. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-5711e33a0f5e|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · definition · condition = Fixed value estimates and zero terminal value · scope = With online changes the simple identity is approximate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-ac777dcd73ef|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
