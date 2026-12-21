---
type: kg-entity
kg_id: rl-variable-discount
entity_kind: concept
aliases: ["State-dependent discounting"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# State-dependent discounting

Allows transition-specific discount factors, including zero at a terminal transition.

## Outgoing

- **has value** Gₜ=Rₜ₊₁+γₜ₊₁Gₜ₊₁=Σ_{k=t}^∞ (∏_{i=t+1}^k γᵢ)Rₖ₊₁ · definition · equation = 12.17 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-dfecbd01106f|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** γₜ = γ(Sₜ) · definition · scope = Termination function changes the definition of return. The bootstrapping degree λ separately controls the algorithm. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-56f61e958fd7|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discount-factor|Discount factor]] · definition · scope = Transition-specific factors encode termination by zero. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-0422acb82a52|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-cc81c7f8b271|Sutton and Barto · Frontiers (PDF 481–502)]]
