---
type: kg-entity
kg_id: tdc
entity_kind: method
aliases: ["TD with gradient correction"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# TD with gradient correction

TDC, also called GTD(0), updates the value weights with a semi-gradient TD term plus a secondary-weight correction.

## Outgoing

- **has value** wₜ₊₁ = wₜ + αρₜ[δₜxₜ−γxₜ₊₁(xₜᵀvₜ)] · definition · complexity = O(d) with the inner product evaluated first · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-8ccac24f511c|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-1ac227b02127|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gradient-td-auxiliary-weights|Gradient-TD correction weights]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-b65bb82b71bb|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-two-time-scale-cascade|Two-time-scale Gradient-TD cascade]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-8aa4a28c9517|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd-lambda|GTD(λ)]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-aff354c61a9b|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tdc-baird-evaluation|TDC on Baird's counterexample]] **evaluates** this entity · observation · step sizes = α = 0.005, β = 0.05 · observation = PBE falls to zero well before value error; the sampled plot and expected updates use different horizontal units. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-c424cae0f013|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
