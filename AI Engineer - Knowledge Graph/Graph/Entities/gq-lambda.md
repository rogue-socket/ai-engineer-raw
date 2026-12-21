---
type: kg-entity
kg_id: gq-lambda
entity_kind: method
aliases: ["GQ(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# GQ(λ)

An action-value method that applies Gradient-TD corrections with eligibility traces.

## Outgoing

- **has value** wₜ₊₁=wₜ+αδₜᵃzₜ−αγₜ₊₁(1−λₜ₊₁)(zₜᵀvₜ)x̄ₜ₊₁; x̄ₜ=Σₐπ(a∣Sₜ)x(Sₜ,a) · definition · secondary = Use the same form as equation 12.30 with the action-value TD error. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-47446a91f9dc|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-f592000dcf33|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-action-trace|Off-policy action-value trace]] · definition · scope = Control if the target policy is greedy-biased. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-533fc2515f6d|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
