---
type: kg-entity
kg_id: rl-dutch-monte-carlo
entity_kind: implementation
aliases: ["Dutch-trace Monte Carlo update"]
tags: ["kg/implementation", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Dutch-trace Monte Carlo update

Accumulates two vectors online to recover all linear Monte Carlo updates once a shared terminal return is observed.

## Outgoing

- **has value** Fₜ=I−αxₜxₜᵀ; zₜ=Fₜzₜ₋₁+xₜ; aₜ=Fₜaₜ₋₁; w_T=a_{T−1}+αGz_{T−1} · definition · equations = 12.13–12.14 · initialization = z₀=x₀, a₀=w₀ as stated in the following derivation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-d2786f7618fc|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** van Hasselt and Sutton 2015 · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-118881d01002|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] · definition · scope = Same end-of-episode result as a sequence of linear MC updates with a single terminal reward and no discounting. O(d) time and memory per step. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-06b856dcb07c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
