---
type: kg-entity
kg_id: true-online-td-lambda
entity_kind: method
aliases: ["True online TD(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# True online TD(λ)

Linear-time implementation that matches the weight sequence of the online λ-return algorithm.

## Outgoing

- **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] · description · derivation = The forward method forms one row of hypothetical weights for each horizon. The backward algorithm reproduces the diagonal weights without replaying each row. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c9944ed14a70|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** wₜ₊₁=wₜ+αδₜzₜ+α(wₜᵀxₜ−wₜ₋₁ᵀxₜ)(zₜ−xₜ) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-270bc55a035a|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] · description · scope = Exact sequence of weights for linear function approximation, with O(d) per-step computation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-449de94f53a2|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-2f70702dfe32|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/van-seijen-true-online-td-2014|van Seijen and Sutton 2014 true online TD(λ)]] **contains** this entity · reported · publication = ICML 31, pages 692–700 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-references#^a-4d951526055d|Sutton and Barto · References (PDF 503–540)]]
