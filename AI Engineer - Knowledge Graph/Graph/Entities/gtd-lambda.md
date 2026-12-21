---
type: kg-entity
kg_id: gtd-lambda
entity_kind: method
aliases: ["GTD(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# GTD(λ)

Trace-based state-value prediction extending TD with gradient correction.

## Outgoing

- **has value** wₜ₊₁=wₜ+αδₜˢzₜ−αγₜ₊₁(1−λₜ₊₁)(zₜᵀvₜ)xₜ₊₁; vₜ₊₁=vₜ+βδₜˢzₜ−β(vₜᵀxₜ)xₜ · definition · equation = Primary update and auxiliary 12.30 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-200895bd10b0|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-aff354c61a9b|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-state-trace|Off-policy state-value trace]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-49901467dda2|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/htd-lambda|HTD(λ)]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-3db726a84e9b|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
