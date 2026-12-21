---
type: kg-entity
kg_id: rl-value-projection
entity_kind: method
aliases: ["Weighted projection onto the representable value space"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Weighted projection onto the representable value space

Find the representable approximation closest in the state-distribution norm.

## Outgoing

- **has value** Figure 11.3 shows a three-state value space and a two-parameter plane of representable functions. The value-error minimizer is Πvπ, while the Bellman error, TD error and projected Bellman error can select distinct points. Reapplying the Bellman operator then projection, when convergent, yields the projected fixed point. · description · figure = 11.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-7e35fb4415e7|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** ‖v‖²_μ=Σₛ μ(s)v(s)²=vᵀDv; v_w=Xw; Πv=X argmin_w‖v−Xw‖²_μ; Π=X(XᵀDX)⁻¹XᵀD · definition · equations = 11.11–11.15 · meaning = Weighted orthogonal projection onto the column space of X. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-5d81c14063af|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] · description · scope = Projection uses the chosen weighting distribution μ, which need not be the target occupancy in off-policy problems. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-4f69bb67c43f|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-aa963ea66fef|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
