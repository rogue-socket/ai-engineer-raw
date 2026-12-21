---
type: kg-entity
kg_id: rl-variable-bootstrap-depth
entity_kind: concept
aliases: ["Variable λ"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Variable λ

Changes the amount of bootstrapping over states or transitions.

## Outgoing

- **has value** Gₜ^{λs}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)v̂(Sₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λs}] · definition · equation = 12.18 · scope = State-value bootstrap · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-d045eea38d2b|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Watkins 1989; Sutton, Precup and Singh 1999; Maei and Sutton 2010; Yu 2012 · reported · scope = Watkins noted a temporary zero λ implements cutting; option and GQ work developed variable γ; Yu developed a different variable λ. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-0bc01ae9b526|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · definition · scope = Changes the solution method, while discounting can change what return is being predicted. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c730bfdea067|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-decay-comparison|Trace decay across four test problems]] **evaluates** this entity · observation · measures = Steps per episode in Mountain Car, cost per episode in Puddle World, RMS value error in random walk, failures per 100,000 steps in cart and pole. · result = Intermediate λ generally gave the best performance in the four reported comparisons. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-7a808b3db848|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
