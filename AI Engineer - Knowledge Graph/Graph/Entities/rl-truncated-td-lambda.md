---
type: kg-entity
kg_id: rl-truncated-td-lambda
entity_kind: method
aliases: ["Truncated TD(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Truncated TD(λ)

Delay each update until its n-step truncation horizon and fit to the truncated λ-return.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] · description · scope = The ideal forward algorithm uses each latest truncated horizon and recomputes the past update sequence; fixed-n truncated TD instead uses one delayed update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-7621c18df135|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Cichosz 1995; van Seijen 2016 · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-fc148dc1dc2f|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ^λ−v̂(Sₜ,wₜ₊ₙ₋₁)]∇v̂(Sₜ,wₜ₊ₙ₋₁) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-279f83e8e7c4|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-lambda-return|Truncated λ-return]] · definition · timing = The first n−1 steps have no update. Finish the delayed updates after termination. · complexity = Efficient per-step computation independent of n, with memory that does depend on n. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8da83704c59f|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
