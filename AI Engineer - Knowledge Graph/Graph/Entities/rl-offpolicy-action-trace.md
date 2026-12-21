---
type: kg-entity
kg_id: rl-offpolicy-action-trace
entity_kind: rule
aliases: ["Off-policy action-value trace"]
tags: ["kg/rule", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Off-policy action-value trace

A trace for action values that weights previous eligibility by the probability ratio while allowing action-value gradient updates.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · scope = At λ=1 and even with episode-end updates, the correspondence for the discussed off-policy methods is in expected updates, rather than sample-by-sample. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-40dd4553e661|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[V̄ₜ(Sₜ₊₁)+λₜ₊₁ρₜ₊₁(Gₜ₊₁^{λa}−q̂(Sₜ₊₁,Aₜ₊₁,wₜ))] · definition · equation = 12.26 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-fb5eb3db1450|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** δₜᵃ=Rₜ₊₁+γₜ₊₁V̄ₜ(Sₜ₊₁)−q̂(Sₜ,Aₜ,wₜ); zₜ=γₜλₜρₜzₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ) · definition · equations = 12.28 and 12.29 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-f8e97f88b0e0|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] · definition · scope = Off-policy Expected Sarsa(λ) with approximate action values. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-e3544e4f7614|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gq-lambda|GQ(λ)]] **uses** this entity · definition · scope = Control if the target policy is greedy-biased. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-533fc2515f6d|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
