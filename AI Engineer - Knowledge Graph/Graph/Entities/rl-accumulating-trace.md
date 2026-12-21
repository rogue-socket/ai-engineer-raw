---
type: kg-entity
kg_id: rl-accumulating-trace
entity_kind: rule
aliases: ["Accumulating trace"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Accumulating trace

Decay the previous eligibility vector then add the current value gradient or feature vector.

## Outgoing

- **has value** z₋₁=0; zₜ=γλzₜ₋₁+∇v̂(Sₜ,wₜ) · definition · equation = 12.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-b1e5d4684589|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-805e512be6be|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/td-conditioning-model|TD model of classical conditioning]] **uses** this entity · definition · scope = Within-trial linear prediction. The target may describe an unconditioned stimulus without serving as reward for improvement of a policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-f41a382086e8|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-166a37e51c96|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
