---
type: kg-entity
kg_id: rl-online-lambda-return
entity_kind: method
aliases: ["Online λ-return algorithm"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Online λ-return algorithm

Replays prior updates with progressively improved targets as more of the episode arrives.

## Outgoing

- **has value** Best-match learning · reported · history = van Seijen's original name for the update-redoing approach. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-ee7f806f7e8c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** w_{t+1}^h=w_t^h+α[Gₜ:ₕ^λ−v̂(Sₜ,w_t^h)]∇v̂(Sₜ,w_t^h); wₜ=w_t^t · definition · scope = Replay from the inherited w₀^h on each horizon h, 0≤t<h≤T, and pass w_T^T to the next episode. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-4330ee976b4c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-lambda-return|Truncated λ-return]] · definition · mechanism = Redo updates from the episode's initial weights whenever the data horizon advances. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-efba4773edac|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-offline-return-evaluation|Online and offline λ-return comparison]] **compares** this entity · observation · result = The online version is slightly better on the end-of-episode metric; the plotted λ=0 line is equal for both. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-cee423990e01|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-td-lambda|Truncated TD(λ)]] **compares** this entity · description · scope = The ideal forward algorithm uses each latest truncated horizon and recomputes the past update sequence; fixed-n truncated TD instead uses one delayed update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-7621c18df135|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-td-lambda|True online TD(λ)]] **depends on** this entity · description · derivation = The forward method forms one row of hypothetical weights for each horizon. The backward algorithm reproduces the diagonal weights without replaying each row. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c9944ed14a70|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-td-lambda|True online TD(λ)]] **implements** this entity · description · scope = Exact sequence of weights for linear function approximation, with O(d) per-step computation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-449de94f53a2|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
