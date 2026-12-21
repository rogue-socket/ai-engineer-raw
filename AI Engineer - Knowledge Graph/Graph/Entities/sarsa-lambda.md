---
type: kg-entity
kg_id: sarsa-lambda
entity_kind: method
aliases: ["Sarsa(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Sarsa(λ)

Extends Sarsa control and prediction to action-value eligibility traces.

## Outgoing

- **has value** Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)q̂(Sₜ₊₁,Aₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λa}] · definition · equation = 12.19 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-46323e882506|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Rummery and Niranjan 1994; van Seijen and Sutton 2014 · reported · scope = Accumulating-control and true-online variants respectively. Figure 12.11 adapts the 2014 evaluation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-13b91b16bca6|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** δₜ=Rₜ₊₁+γq̂(Sₜ₊₁,Aₜ₊₁,wₜ)−q̂(Sₜ,Aₜ,wₜ); zₜ=γλzₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · equations = 12.15 and 12.16 plus the backward trace · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-04e751f37ebf|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] · observation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8152d13f3461|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-a01762b0b9c4|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · illustration · scope = Use n-step action-value returns at each leaf and reserve the last λ-tail weight for full return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-b821ca276ace|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-replacing-trace|Replacing trace]] · definition · scope = Binary features allow choice between adding one to active trace entries and replacing them by one. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-473a67231a5c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-forward-sarsa-lambda|Forward Sarsa(λ)]] **subtype of** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-f9492335c038|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gridworld-credit-assignment-example|Gridworld trace credit assignment]] **compares** this entity · illustration · condition = Initial action values zero, all rewards zero except at the goal. · result = One-step Sarsa increases the last action. Ten-step Sarsa credits ten actions equally when γ=1. Traces spread fading credit over the entire past. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-70fc5fd9d276|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sarsa-trace-mountain-car-comparison|Mountain Car trace comparisons]] **compares** this entity · observation · metric = Steps per episode over first 50 episodes and 100 runs. · condition = Replacing traces and eight tilings. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-15d34d338761|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-sarsa-lambda|True online Sarsa(λ)]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-be3cb1b2d700|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
