---
type: kg-entity
kg_id: rl-gradient-td-auxiliary-weights
entity_kind: concept
aliases: ["Gradient-TD correction weights"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Gradient-TD correction weights

A second learned vector approximating the inverse feature second moment multiplied by the expected TD update.

## Outgoing

- **has value** v ≈ E[xₜxₜᵀ]⁻¹ E[ρₜδₜxₜ] · definition · equation = 11.28 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-eeba6de42707|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has value** vₜ₊₁ = vₜ + βρₜ(δₜ−vₜᵀxₜ)xₜ · definition · constraint = β > 0 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-32dc5f8fe11e|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-407ac96a66e3|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-two-time-scale-cascade|Two-time-scale Gradient-TD cascade]] **depends on** this entity · description · condition = In a two-time-scale proof, the secondary weights learn faster, so the primary update treats them as approximately converged. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-23216460a9d1|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-b65bb82b71bb|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
