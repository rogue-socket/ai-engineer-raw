---
type: kg-entity
kg_id: rl-offpolicy-state-trace
entity_kind: rule
aliases: ["Off-policy state-value trace"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Off-policy state-value trace

An accumulating eligibility trace for state values with per-decision importance weighting and control variates.

## Outgoing

- **has value** Gₜ^{λs}=ρₜ(Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)v̂(Sₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λs}])+(1−ρₜ)v̂(Sₜ,wₜ) · definition · equation = 12.22 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-aaf0ae4b8d6c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Precup et al. 2000 and 2001 · reported · scope = Historical account credits later general state-dependent formulations and calls the textbook's Expected Sarsa(λ) formulation apparently novel. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-1f0a13a3e1fa|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** δₜˢ=Rₜ₊₁+γₜ₊₁v̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); zₜ=ρₜ[γₜλₜzₜ₋₁+∇v̂(Sₜ,wₜ)] · definition · equations = 12.23 and 12.25 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-ee861e95da21|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] · definition · scope = Derive a backward trace from the sum over forward updates. Approximation becomes exact for fixed value weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-ba72002236e2|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd-lambda|GTD(λ)]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-49901467dda2|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
