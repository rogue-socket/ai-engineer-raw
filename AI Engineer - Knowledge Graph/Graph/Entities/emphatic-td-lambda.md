---
type: kg-entity
kg_id: emphatic-td-lambda
entity_kind: method
aliases: ["Emphatic TD(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Emphatic TD(λ)

A trace-based extension of Emphatic TD with variable bootstrapping and follow-on emphasis.

## Outgoing

- **has value** Mₜ=λₜIₜ+(1−λₜ)Fₜ; Fₜ=ρₜ₋₁γₜFₜ₋₁+Iₜ · definition · initial = F₀=I₀ · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-145928e821bd|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** zₜ=ρₜ(γₜλₜzₜ₋₁+Mₜxₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-4b311098394f|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-9c0d1f0dfca5|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-follow-on-emphasis|Follow-on emphasis]] · definition · scope = Can guarantee linear convergence with state-dependent λ under appropriate assumptions, at a cost of high variance. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-64d0655e017c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
