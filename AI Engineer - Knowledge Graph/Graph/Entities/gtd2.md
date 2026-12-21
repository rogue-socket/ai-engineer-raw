---
type: kg-entity
kg_id: gtd2
entity_kind: method
aliases: ["GTD2"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# GTD2

A linear-complexity Gradient-TD method using a second weight vector to approximate the projected Bellman error gradient.

## Outgoing

- **has constraint** For the cited two-time-scale proof, the primary to secondary step-size ratio α/β tends to zero. · description · constraint = α/β tends to zero in the described asymptotic analysis. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-d7871b6db255|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has constraint** O(d) work per step and O(d) storage · description · condition = Evaluate the inner product first. d is the number of value weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-aea846dfdb69|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has value** wₜ₊₁ = wₜ + αρₜ(xₜ−γxₜ₊₁)(xₜᵀvₜ) · definition · derivation = Equation 11.29 followed by sampling · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-3446f13b33c6|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-18389ede5fb7|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gradient-td-auxiliary-weights|Gradient-TD correction weights]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-407ac96a66e3|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-two-time-scale-cascade|Two-time-scale Gradient-TD cascade]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-03051f3b5753|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-c708ebd29e81|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
