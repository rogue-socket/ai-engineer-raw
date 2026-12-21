---
type: kg-entity
kg_id: rl-dutch-trace
entity_kind: rule
aliases: ["Dutch trace"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Dutch trace

Eligibility trace with a correction depending on its overlap with current features.

## Outgoing

- **has value** van Seijen and Sutton 2014; van Hasselt, independently · reported · scope = Dutch traces are named for the two researchers' contributions. Replacing traces are attributed to Singh and Sutton 1996. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-1ee6792525f3|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** zₜ=γλzₜ₋₁+(1−αγλzₜ₋₁ᵀxₜ)xₜ · definition · equation = 12.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-3d3ce706a943|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-1cceeb2f8765|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · scope = Precompute auxiliary vectors while collecting the episode, then apply the update when the return is observed. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-81273a8945b3|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-monte-carlo|Dutch-trace Monte Carlo update]] **uses** this entity · definition · scope = Same end-of-episode result as a sequence of linear MC updates with a single terminal reward and no discounting. O(d) time and memory per step. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-06b856dcb07c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-sarsa-lambda|True online Sarsa(λ)]] **uses** this entity · definition · scope = Initialize zero trace and old action value at the start of each episode, and use state–action feature vectors. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-9c373861dd8c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-td-lambda|True online TD(λ)]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-2f70702dfe32|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
