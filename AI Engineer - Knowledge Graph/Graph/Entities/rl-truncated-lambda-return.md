---
type: kg-entity
kg_id: rl-truncated-lambda-return
entity_kind: concept
aliases: ["Truncated λ-return"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Truncated λ-return

A λ-return stopped at the available data horizon, with remaining weight on the longest available return.

## Outgoing

- **has value** Gₜ:ₕ^λ=(1−λ)Σ_{n=1}^{h−t−1}λⁿ⁻¹Gₜ:ₜ₊ₙ + λ^(h−t−1)Gₜ:ₕ · definition · equation = 12.9 · domain = 0 ≤ t < h ≤ T · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-707b2e8edf7f|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Gₜ:ₜ₊ₖ^λ=v̂(Sₜ,wₜ₋₁)+Σ_{i=t}^{t+k−1}(γλ)^(i−t)δ′ᵢ; δ′ₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ₋₁) · definition · equation = 12.10 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-91f8393b0574|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-1e45af3be4d5|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] **uses** this entity · definition · mechanism = Redo updates from the episode's initial weights whenever the data horizon advances. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-efba4773edac|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-td-lambda|Truncated TD(λ)]] **uses** this entity · definition · timing = The first n−1 steps have no update. Finish the delayed updates after termination. · complexity = Efficient per-step computation independent of n, with memory that does depend on n. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8da83704c59f|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
